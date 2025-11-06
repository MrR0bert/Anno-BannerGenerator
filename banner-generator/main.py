import argparse
import os
from PIL import Image
from pathlib import Path

BASE_MAP_WIDTH = 1300
BASE_MAP_HEIGHT = 640
BASE_MAP_BACKGROUND = "#797272"

ASSET_PATH = "assets"
ASSET_TARGET_WIDTH = 253
ASSET_INITIAL_OFFSET_X = 19
ASSET_INITIAL_OFFSET_Y = 0

# The amount of banners that fit on a single map
MAX_BANNERS_PER_MAP = 5

OUTPUT_FOLDER = "output"

def resize_image_keep_aspect(image, target_width):
    w, h = image.size
    scale = target_width / w
    new_height = int(h * scale)
    return image.resize((target_width, new_height), Image.Resampling.LANCZOS)

def add_banner( map: Image, category: str, banner_path: str, banner_count: int ):
    if not os.path.exists( banner_path ):
        raise FileNotFoundError(f"Unable to add {banner_path} becuase the file could not be found")
    
    print(f"- ({banner_count}) Adding {banner_path} to map")
    banner_image = Image.open( banner_path ).convert( "RGBA" )
    banner_image = resize_image_keep_aspect( banner_image, ASSET_TARGET_WIDTH )

    # If there is no more space on this map, save it and start a new map
    if( banner_count > 0 and (banner_count % MAX_BANNERS_PER_MAP) == 0):
        print(f"- [!] No more space on this map, saving and creating a new one")
        save_banner_map( map, category, banner_count )
        map = new_banner_map()
    
    x_offset_multiplier = ( banner_count % MAX_BANNERS_PER_MAP ) # 0%5=0, 1%5=1, 2%5=2, 3%5=3, 4%5=4
    x_offset = ASSET_INITIAL_OFFSET_X + (x_offset_multiplier * ASSET_TARGET_WIDTH)

    print(f"- Pasting {banner_path} at offset {x_offset}")
    map.paste( banner_image, (x_offset, ASSET_INITIAL_OFFSET_Y), banner_image )

    return map

def save_banner_map( map: Image, category: str, banner_count: int ):
    iteration = 1 if banner_count <= 5 else (banner_count // MAX_BANNERS_PER_MAP) # Determine the current iteration
    banner_map_filename = f"{OUTPUT_FOLDER}/map_{category.lower()}_{iteration:02d}.png"
    map.save( banner_map_filename )
    print(f"- Saved map as {banner_map_filename}")

def new_banner_map():
    map = Image.new( "RGB", (BASE_MAP_WIDTH, BASE_MAP_HEIGHT), BASE_MAP_BACKGROUND )
    map = map.convert( "RGBA" )
    return map

def generate( banner_path="assets" ):
    # Load all the asset catagories into memory
    assetCategories = Path( ASSET_PATH )
    
    for category in assetCategories.iterdir():
        if category.is_dir():
            print(f"Processing category: {category.name}")
            map = new_banner_map()
            banner_count = 0

            for banner_file in category.glob( "*.png" ):
                print(f"- Processing file: {banner_file.name}")
                map = add_banner( map, category.name, banner_file, banner_count )
                banner_count += 1
            
            save_banner_map( map, category.name, banner_count )
            print(f"Done processing category {category.name}")

def main():
    generate()

if __name__ == "__main__":
    main()