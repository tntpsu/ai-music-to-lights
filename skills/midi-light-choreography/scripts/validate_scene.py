#!/usr/bin/env python3
"""Validate the portable RGB scene contract offline; does not contact lights."""
import argparse
import hashlib
import json
import math
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def integer(value, label, minimum=0):
    require(type(value) is int and value >= minimum, label+' must be an integer >= '+str(minimum))
    return value


def identifier(value, label):
    require(isinstance(value, str) and bool(value.strip()), label+' must be a nonempty string')
    return value


def validate(scene):
    require(isinstance(scene, dict) and type(scene.get('schema_version')) is int and scene['schema_version'] == 1,
            'schema_version must be 1')
    identifier(scene.get('name'), 'name')
    integer(scene.get('fps'), 'fps', 1)
    geometry = scene.get('geometry', {})
    require(isinstance(geometry, dict), 'geometry must be an object')
    identifier(geometry.get('units'), 'geometry.units')
    require(geometry.get('view') in ('front', 'top', '3d'), 'geometry.view must be front, top, or 3d')
    require(type(geometry.get('estimated')) is bool, 'geometry.estimated must be boolean')
    controllers = scene.get('controllers')
    require(isinstance(controllers, list) and controllers, 'controllers must be a nonempty list')
    limits, outputs, owned, reserved = {}, {}, {}, {}
    for c in controllers:
        require(isinstance(c, dict), 'each controller must be an object')
        key = identifier(c.get('id'), 'controller.id')
        require(key not in limits, 'duplicate controller '+key)
        limits[key] = integer(c.get('configured_pixels'), key+'.configured_pixels', 1)
        owned[key], reserved[key] = {}, []
        if 'outputs' in c:
            require(isinstance(c['outputs'], list), key+'.outputs must be a list')
            names, spans = set(), []
            for output in c['outputs']:
                require(isinstance(output, dict), 'each output must be an object')
                name = identifier(output.get('id'), key+'.output.id')
                require(name not in names, 'duplicate output '+key+'/'+name)
                names.add(name)
                a = integer(output.get('start'), key+'/'+name+'.start')
                b = a+integer(output.get('count'), key+'/'+name+'.count', 1)
                require(b <= limits[key], 'output outside controller range: '+key+'/'+name)
                require(all(b <= x or a >= y for x, y in spans), 'overlapping outputs: '+key)
                spans.append((a,b))
            outputs[key] = spans
    props = scene.get('props')
    require(isinstance(props, list) and props, 'props must be a nonempty list')
    prop_names = set()
    for prop in props:
        require(isinstance(prop, dict), 'each prop must be an object')
        name = identifier(prop.get('id'), 'prop.id')
        require(name not in prop_names, 'duplicate prop '+name)
        prop_names.add(name)
        identifier(prop.get('kind'), name+'.kind')
        require(isinstance(prop.get('groups', []), list) and all(isinstance(g,str) and g.strip() for g in prop.get('groups', [])), name+'.groups must be strings')
        pixels = prop.get('pixels')
        require(isinstance(pixels,list) and pixels, name+'.pixels must be nonempty')
        for pixel in pixels:
            require(isinstance(pixel,dict), name+'.pixel must be an object')
            controller = pixel.get('controller')
            require(isinstance(controller,str) and controller in limits, name+': unknown controller')
            index = integer(pixel.get('index'), name+'.pixel.index')
            require(index < limits[controller], name+': pixel outside controller range')
            require(index not in owned[controller], 'duplicate pixel '+controller+'/'+str(index))
            if controller in outputs:
                require(any(a <= index < b for a,b in outputs[controller]), name+': pixel outside declared outputs')
            position = pixel.get('position')
            require(isinstance(position,list) and len(position)==3 and all(type(v) in (int,float) and math.isfinite(v) for v in position), name+': position must contain three finite coordinates')
            for field in ('path_u','height_u'):
                if field in pixel:
                    value=pixel[field]
                    require(type(value) in (int,float) and math.isfinite(value) and 0 <= value <= 1, name+': '+field+' must be between 0 and 1')
            owned[controller][index] = name
    ranges = scene.get('reserved_pixels', [])
    require(isinstance(ranges,list), 'reserved_pixels must be a list')
    for item in ranges:
        require(isinstance(item,dict), 'reserved range must be an object')
        key=item.get('controller')
        require(isinstance(key,str) and key in limits, 'reserved range has unknown controller')
        a=integer(item.get('start'), 'reserved.start')
        b=a+integer(item.get('count'), 'reserved.count', 1)
        require(b <= limits[key], 'reserved range outside '+key)
        require(all(b <= x or a >= y for x,y in reserved[key]), 'overlapping reserved ranges: '+key)
        require(not any(a <= i < b for i in owned[key]), 'reserved range overlaps active pixel: '+key)
        reserved[key].append((a,b))
    summary=[]
    for key,count in limits.items():
        inactive=sum(b-a for a,b in reserved[key])
        require(len(owned[key])+inactive == count, key+': configured addresses are missing active pixels or explicit reservations')
        summary.append({'id':key,'configured_pixels':count,'physical_pixels':len(owned[key]),'reserved_pixels':inactive})
    return {'valid':True,'scene':scene['name'],'fps':scene['fps'],'props':len(props),
            'physical_pixels':sum(len(v) for v in owned.values()),
            'configured_pixels':sum(limits.values()),'controllers':summary,'geometry_estimated':geometry['estimated']}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scene',type=Path)
    parser.add_argument('--out',type=Path)
    args=parser.parse_args()
    if args.out and args.out.resolve()==args.scene.resolve():
        parser.error('Output must differ from the scene input')
    try:
        raw=args.scene.read_bytes()
        result=validate(json.loads(raw))
        result['source_sha256']=hashlib.sha256(raw).hexdigest()
        if args.out:
            args.out.write_text(json.dumps(result,indent=2)+'\n')
    except (ValueError,OSError) as error:
        parser.exit(1,str(error)+'\n')
    print(json.dumps(result))


if __name__=='__main__':
    main()
