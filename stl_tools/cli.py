import click
import trimesh
from pathlib import Path

@click.group()
def cli():
    """STL manipulation tools"""
    pass

@cli.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('--factor', '-f', default=0.90, help='Scale factor')
@click.option('--output', '-o', help='Output filename')
def scale(input_file, factor, output):
    """Scale an STL file"""
    mesh = trimesh.load(input_file)
    mesh.apply_scale(factor)
    
    output = output or input_file.replace('.stl', f'_scaled_{factor}.stl')
    mesh.export(output)
    click.echo(f"Scaled {input_file} by {factor} → {output}")

@cli.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('--from-unit', default='cm', help='Source unit')
@click.option('--to-unit', default='mm', help='Target unit')
@click.option('--output', '-o', help='Output filename')
def convert(input_file, from_unit, to_unit, output):
    """Convert STL units"""
    scale_map = {
        ('cm', 'mm'): 10.0,
        ('mm', 'cm'): 0.1,
        ('in', 'mm'): 25.4,
        ('mm', 'in'): 0.0393701,
    }
    
    scale_factor = scale_map.get((from_unit, to_unit))
    if not scale_factor:
        click.echo(f"Unknown conversion: {from_unit} → {to_unit}")
        return
    
    mesh = trimesh.load(input_file)
    mesh.apply_scale(scale_factor)
    
    output = output or input_file.replace('.stl', f'_{to_unit}.stl')
    mesh.export(output)
    click.echo(f"Converted {input_file}: {from_unit} → {to_unit}")

@cli.command()
@click.argument('pattern', default='*.stl')
@click.option('--factor', '-f', default=0.90)
def batch_scale(pattern, factor):
    """Scale multiple STL files"""
    from pathlib import Path
    for file in Path('.').glob(pattern):
        mesh = trimesh.load(str(file))
        mesh.apply_scale(factor)
        output = str(file).replace('.stl', f'_scaled.stl')
        mesh.export(output)
        click.echo(f"✓ {file.name} → {output}")

@cli.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('--axis', type=click.Choice(['x', 'y', 'z']), default='z')
@click.option('--degrees', '-d', default=90, help='Rotation angle')
@click.option('--output', '-o')
def rotate(input_file, axis, degrees, output):
    """Rotate an STL file"""
    import numpy as np
    
    mesh = trimesh.load(input_file)
    
    # Convert to radians
    angle = np.radians(degrees)
    
    # Create rotation matrix
    if axis == 'x':
        matrix = trimesh.transformations.rotation_matrix(angle, [1, 0, 0])
    elif axis == 'y':
        matrix = trimesh.transformations.rotation_matrix(angle, [0, 1, 0])
    else:  # z
        matrix = trimesh.transformations.rotation_matrix(angle, [0, 0, 1])
    
    mesh.apply_transform(matrix)
    
    output = output or input_file.replace('.stl', f'_rotated_{degrees}.stl')
    mesh.export(output)
    click.echo(f"Rotated {input_file} {degrees}° around {axis}-axis → {output}")
    
            
if __name__ == '__main__':
    cli()
