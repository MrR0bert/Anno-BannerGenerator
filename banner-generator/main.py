import argparse
import os
from PIL import Image


def create_banner_base( width=1300, height=640, color="#797272" ):
    return Image.new( "RGB", (width, height), color )

def resize_image_keep_aspect(image, target_width):
    w, h = image.size
    scale = target_width / w
    new_height = int(h * scale)
    return image.resize((target_width, new_height), Image.Resampling.LANCZOS)

def import_banner( base_image, banner_path, x_offset=19, y_offset=0, target_width=253 ):
    """Importing overlay banner into base image"""
    if not os.path.exists( banner_path ):
        raise FileNotFoundError(f"Banner image not found at {banner_path}")
    
    banner_image = Image.open( banner_path ).convert( "RGBA" )

    banner_image = resize_image_keep_aspect( banner_image, target_width )

    base = base_image.convert( "RGBA" )
    base.paste( banner_image, (x_offset,y_offset), banner_image )

    return base

def generate(
        width=1300,
        height=640,
        color="#797272",
        banner_path=None,
        output_path="banner.png",
):
    banner = create_banner_base(width, height, color)

    if banner_path:
        banner = import_banner( banner, banner_path )
    
    banner.save( output_path )
    print(f"Finished creating banner at {output_path}")

def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate a PNG banner file"
    )

    parser.add_argument("--width", type=int, default=1300, help="Banner width in pixels")
    parser.add_argument("--height", type=int, default=640, help="Banner height in pixels")
    parser.add_argument("--color", type=str, default="#797272", help="Background color (hex or name)")
    parser.add_argument("--output", type=str, default="banner.png", help="Output file path")
    parser.add_argument("--banner", type=str, help="Path to an overlay PNG to paste at x=19, y=0")

    return parser.parse_args()

def main():
    args = parse_args()
    generate(
        args.width,
        args.height,
        args.color,
        args.banner,
        args.output
    )

if __name__ == "__main__":
    main()