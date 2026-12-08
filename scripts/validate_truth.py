#!/usr/bin/env python3
"""Validate restricted engineering YAML records."""
import argparse
import json
import os
import shlex
import stat
import sys
from fnmatch import fnmatch
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

try:
    import yaml
    from jsonschema import Draft202012Validator
except ImportError:
    if __name__ != '__main__':
        raise
    install = shlex.join([sys.executable, '-m', 'pip', 'install', '-r', str(ROOT / 'requirements.txt')])
    print('Cannot validate: Python dependencies are unavailable.', file=sys.stderr)
    print(f'Install them in this Python environment:\n  {install}', file=sys.stderr)
    sys.exit(2)

PREFIX = dict(requirement='REQ', source='SRC', contract='CON', artifact='ART', test='TEST', observation='OBS')
TARGETS = dict(refined_by={'REQ','CON'}, implemented_by={'ART'}, verified_by={'TEST'}, derived_from=set(PREFIX.values()))

class Loader(yaml.BaseLoader):
    pass

def mapping(loader, node):
    result = {}
    for k, v in node.value:
        if not isinstance(k, yaml.ScalarNode):
            raise ValueError('complex mapping keys forbidden')
        key = loader.construct_object(k)
        if key in result:
            raise ValueError(f'duplicate mapping key: {key}')
        result[key] = loader.construct_object(v)
    return result
Loader.add_constructor('tag:yaml.org,2002:map', mapping)

def load_restricted(path):
    source = path.read_text(encoding='utf-8-sig')
    events = list(yaml.parse(source))
    for event in events:
        if isinstance(event, yaml.events.AliasEvent):
            raise ValueError('YAML aliases forbidden')
        if isinstance(event, (yaml.events.ScalarEvent, yaml.events.SequenceStartEvent, yaml.events.MappingStartEvent)):
            if event.anchor is not None:
                raise ValueError('YAML anchors forbidden')
            if event.tag is not None:
                raise ValueError('explicit YAML tags forbidden')
    if sum(isinstance(e, yaml.events.DocumentStartEvent) for e in events) != 1:
        raise ValueError('expected exactly one YAML document')
    data = yaml.load(source, Loader=Loader)
    if not isinstance(data, dict):
        raise ValueError('top-level mapping required')
    return data

def discover_inputs(directory, errors):
    files = []
    unsupported_files = []
    pending_directories = [directory]
    while pending_directories:
        folder = pending_directories.pop()
        subdirectories = []
        try:
            with os.scandir(folder) as entries:
                for entry in entries:
                    path = folder / entry.name
                    try:
                        is_directory = entry.is_dir(follow_symlinks=False)
                    except OSError as exc:
                        errors.append(f'{path}: cannot inspect directory entry: {exc.strerror or exc}')
                        continue
                    if is_directory:
                        subdirectories.append(path)
                    elif fnmatch(entry.name, '*.yaml'):
                        files.append(path)
                    elif entry.name.endswith('.yml'):
                        unsupported_files.append(path)
        except OSError as exc:
            errors.append(f'{folder}: cannot scan directory: {exc.strerror or exc}')
        pending_directories.extend(sorted(subdirectories, reverse=True))
    return sorted(files), sorted(unsupported_files)

def validate_path(directory):
    schema = json.loads((ROOT/'schemas/knowledge.schema.json').read_text(encoding='utf-8'))
    validator = Draft202012Validator(schema)
    errors = []
    files, unsupported_files = discover_inputs(directory, errors)
    count = len(files)
    for path in unsupported_files:
        try:
            if not stat.S_ISREG(path.stat().st_mode):
                continue
        except OSError:
            # The suffix remains reportable even if the entry cannot be inspected.
            pass
        errors.append(f'{path}: unsupported .yml file extension; use .yaml')
    records = []
    kind_by_id = {}
    for path in files:
        try:
            if not stat.S_ISREG(path.stat().st_mode):
                count -= 1
                continue
            record = load_restricted(path)
        except OSError as exc:
            errors.append(f'{path}: cannot read YAML file: {exc.strerror or exc}')
            continue
        except (ValueError, yaml.YAMLError, UnicodeError) as exc:
            errors.append(f'{path}: {exc}')
            continue
        for err in validator.iter_errors(record):
            errors.append(f'{path} [{"/".join(map(str,err.path)) or "root"}]: {err.message}')
        records.append((path, record))
        ident = record.get('id')
        if not isinstance(ident, str):
            continue
        kind = record.get('kind')
        if not isinstance(kind, str) or kind not in PREFIX:
            # The ID still resolves even when the kind cannot be checked.
            kind = None
        if ident in kind_by_id:
            errors.append(f'{path}: duplicate id {ident}')
        else:
            kind_by_id[ident] = kind
        if kind is not None and not ident.startswith(PREFIX[kind] + '-'):
            errors.append(f'{path}: mismatched id and kind')
    for path, record in records:
        ident = record.get('id')
        origin = record.get('origin')
        if isinstance(origin, str):
            if origin == ident:
                errors.append(f'{path}: self origin')
            elif origin not in kind_by_id:
                errors.append(f'{path}: missing origin {origin}')
            elif kind_by_id[origin] not in (None, 'source'):
                errors.append(f'{path}: origin must be source')
        relations = record.get('relations')
        if not isinstance(relations, dict):
            continue
        for rel, targets in relations.items():
            if rel not in TARGETS or not isinstance(targets, list):
                continue
            for target in targets:
                if not isinstance(target, str):
                    continue
                if target == ident:
                    errors.append(f'{path}: self reference')
                elif target not in kind_by_id:
                    errors.append(f'{path}: missing relation target {target}')
                elif target.split('-')[0] not in TARGETS[rel]:
                    errors.append(f'{path}: invalid {rel} target {target}')
    if not count and not errors:
        errors.append('no .yaml files found')
    return errors, count

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    args = parser.parse_args()
    try:
        root_mode = args.directory.stat().st_mode
    except (FileNotFoundError, NotADirectoryError):
        parser.error('expected existing directory')
    except OSError:
        # The scanner will report an inaccessible root with the validation summary.
        pass
    else:
        if not stat.S_ISDIR(root_mode):
            parser.error('expected existing directory')
    errors, count = validate_path(args.directory)
    for error in errors:
        print('ERROR:', error, file=sys.stderr)
    print(f'{"FAIL" if errors else "PASS"}: {count} YAML records; {len(errors)} errors')
    return int(bool(errors))

if __name__ == '__main__':
    sys.exit(main())
