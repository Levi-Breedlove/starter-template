#!/usr/bin/env python3
"""Render a Project Scaffolder model offline. Uses the approved AWS ZIP and Node."""
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import zipfile

# Review artwork, the key inventory and visual fixtures together before updating.
ARCHIVE_SHA256 = "d2d166c453526471749d520e0db022c459abef759d2946cf2dd1d1c992dc6526"
ALIASES = """
users|Users|Res_Users_48_Light.svg
client|Client|Res_Client_48_Light.svg
cloudfront|Amazon CloudFront
cognito|Amazon Cognito
s3|Amazon S3|Amazon-Simple-Storage-Service
apigateway|Amazon API Gateway
lambda|AWS Lambda
dynamodb|Amazon DynamoDB
cloudwatch|Amazon CloudWatch
iam|AWS IAM|AWS-Identity-and-Access-Management
waf|AWS WAF
route53|Amazon Route 53
ec2|Amazon EC2
eks|Amazon EKS|Amazon-Elastic-Kubernetes-Service
ecs|Amazon ECS|Amazon-Elastic-Container-Service
ecr|Amazon ECR|Amazon-Elastic-Container-Registry
fargate|AWS Fargate
alb|Application Load Balancer|Res_Elastic-Load-Balancing_Application-Load-Balancer_48.svg
igw|Internet gateway|Res_Amazon-VPC_Internet-Gateway_48.svg
nat|NAT gateway|Res_Amazon-VPC_NAT-Gateway_48.svg
aurora|Amazon Aurora
rds|Amazon RDS
sns|Amazon SNS|Amazon-Simple-Notification-Service
sqs|Amazon SQS|Amazon-Simple-Queue-Service
eventbridge|Amazon EventBridge
stepfunctions|AWS Step Functions
bedrock|Amazon Bedrock
kms|AWS KMS|AWS-Key-Management-Service
secrets|AWS Secrets Manager
cloudtrail|AWS CloudTrail
codepipeline|AWS CodePipeline
codebuild|AWS CodeBuild
amplify|AWS Amplify
cloud|AWS Cloud|AWS-Cloud_32.svg
region|Region|Region_32.svg
account|AWS account|AWS-Account_32.svg
vpc|VPC|Virtual-private-cloud-VPC_32.svg
private|Private subnet|Private-subnet_32.svg
public|Public subnet|Public-subnet_32.svg
"""


def catalog(archive):
    """Use stable Site IDs for services, categories, groups and resources."""
    aliases = {}
    for line in ALIASES.strip().splitlines():
        key, label, *rest = line.split('|')
        name = rest[0] if rest else label.replace(' ', '-')
        aliases[name if name.endswith('.svg') else 'Arch_' + name + '_64.svg'] = (key, label)
    keys = {}
    for path in sorted(archive.namelist()):
        if path.startswith('__') or not path.endswith('.svg'):
            continue
        folder, *middle, f = path.split('/')
        group = {'Architecture-Service': 'Service', 'Architecture-Group': 'Group',
                 'Resource': 'Resource', 'Category': 'Category'}[folder.split('-Icons')[0]]
        multi = group in ('Category', 'Service')
        if multi and not f.endswith('_64.svg'):
            continue
        category = re.sub('^(Arch_|Res_)', '', middle[0]).replace('-', ' ') if middle and group != 'Category' else group
        title = re.sub(r'_(16|32|48|64)(?=_|$)', '', re.sub('^(Arch-Category_|Arch_|Res_)', '', f[:-4]))
        label = re.sub('[-_]+', ' ', title).strip()
        key = re.sub(r'[^a-z0-9]+', '-', re.sub('^(Amazon |AWS )', '', label).lower()).strip('-')
        if group != 'Service':
            key = group.lower() + '-' + key
        key, label = aliases.get(f, (key, label))
        if key in keys:
            key += '-' + re.sub('[^a-z0-9]+', '-', category.lower())
        if key in keys:
            raise ValueError('Ambiguous icon ID ' + key)
        if multi:
            path = path.replace('/64/', '/48/').replace('Category_64/', 'Category_48/').replace('_64.svg', '_48.svg')
        keys[key] = {'name': label, 'group': group, 'path': path}
    return keys


def load_art(path, model):
    with path.open('rb') as src:
        sha = hashlib.sha256()
        for chunk in iter(lambda: src.read(1024 * 1024), b''):
            sha.update(chunk)
        if sha.hexdigest() != ARCHIVE_SHA256:
            raise ValueError('Unrecognized AWS icon release. Check the approved archive and guidance.')
        src.seek(0)
        with zipfile.ZipFile(src) as archive:
            icons = catalog(archive)
            if model is None:
                return icons
            diagram = model['diagram']
            names = {node['icon'] for node in diagram['nodes']}
            names.update(group['kind'] for group in diagram.get('groups', []) if group['kind'] in icons)
            if len(names) > 72 or any(name not in icons for name in names):
                raise ValueError('Check icon IDs with --list and split dense views.')
            return {k: dict(icons[k], image=base64.b64encode(archive.read(icons[k]['path'])).decode('ascii'))
                    for k in sorted(names)}


def render(model, icons):
    node = shutil.which('node')
    if not node:
        raise ValueError('Regeneration needs Node.js. Existing SVG and draw.io files can be opened directly.')
    runner = Path(__file__).with_suffix('.mjs').resolve(strict=True)
    # JSON travels via stdin. Never evaluate model fields or give them to a shell.
    r = subprocess.run([node, str(runner)], timeout=30, capture_output=True,
                       input=json.dumps(dict(model=model, icons=icons)).encode(),
                       env={k: v for k, v in os.environ.items() if not k.upper().startswith('NODE_')})
    if r.returncode:
        raise ValueError(r.stderr.decode('utf8', 'replace')[:480])
    return json.loads(r.stdout)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('model', nargs='?', type=Path, help='architecture.json or an exported plan')
    cli.add_argument('--icons', required=True, type=Path, help='Approved AWS Architecture Icons ZIP')
    cli.add_argument('--list', action='store_true', help='List every supported icon ID')
    cli.add_argument('--output', type=Path, help='New output directory inside the project')
    args = cli.parse_args()
    if args.list:
        for key, record in sorted(load_art(args.icons, None).items()):
            print(key, record['name'])
        return
    if not args.model or not args.output:
        cli.error('Specify a model and --output, or use --list.')
    if args.model.stat().st_size > 256 * 1024:
        raise ValueError('Split the model into smaller views.')
    if args.output.is_absolute() or '..' in args.output.parts or not args.output.resolve().is_relative_to(Path.cwd()):
        raise ValueError('Choose a new directory inside this working directory.')
    data = json.loads(args.model.read_bytes())
    model = dict(name=data['name'], diagram=data['diagram'])
    icons = load_art(args.icons, model)
    result = render(model, icons)
    files = {key: result[key].encode('utf8') for key in
             ('architecture.json', 'architecture.svg', 'architecture.drawio')}
    # Validate before creating the directory. Refuse all existing paths including symlinks.
    args.output.mkdir(parents=True, exist_ok=False)
    for name, content in files.items():
        with (args.output / name).open('xb') as dst:
            dst.write(content)
    print('Created three proposed architecture files in', args.output)


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError, AttributeError, RecursionError,
            subprocess.SubprocessError, zipfile.BadZipFile) as error:
        sys.exit(f'Cannot render architecture. {error}')

