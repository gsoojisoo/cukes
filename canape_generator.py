import random
import svgwrite

canvas_size = 200  # Size of each tile
tile_opacity = 0.5
background_color = "#f7f7f7"

def random_green(hue_shift=0):
    greenish = [(150, 255, 150), (190, 255, 200), (200, 255, 150), (180, 230, 170)]
    r, g, b = random.choice(greenish)
    opacity = random.uniform(0.2, 0.6)
    return f"rgb({r},{g},{b})", opacity

def random_slightly_darker(color):
    rgb = list(map(int, color[4:-1].split(',')[:3]))
    darkened = [max(0, int(c * random.uniform(0.6, 0.9))) for c in rgb]
    opacity = random.uniform(0.3, 0.6)
    return f"rgb({darkened[0]},{darkened[1]},{darkened[2]})", opacity

def generate_tile(dwg):
    tile = dwg.g()
    # Base white square
    tile.add(dwg.rect(insert=(0, 0), size=(canvas_size, canvas_size), fill="white", fill_opacity=tile_opacity))

    # Base circle(s)
    base_positions = [(random.randint(60, 100), random.randint(60, 100))]
    if random.random() < 0.5:
        base_positions.append((base_positions[0][0] + random.randint(20, 30), base_positions[0][1] + random.randint(20, 30)))
    
    for i, pos in enumerate(base_positions):
        fill_color, fill_opacity = random_green()
        if i == 1:
            fill_color, fill_opacity = "rgb(255,255,150)", 0.4  # yellow-ish for overlap
        tile.add(dwg.circle(center=pos, r=40, fill=fill_color, fill_opacity=fill_opacity))
        if random.random() < 0.5:
            rim_color, rim_opacity = random_slightly_darker(fill_color)
            tile.add(dwg.circle(center=pos, r=42, fill="none", stroke=rim_color, stroke_opacity=rim_opacity, stroke_width=4))

    # Thin rectangle accents
    for _ in range(random.randint(0, 3)):
        angle = random.randint(10, 170)
        x, y = random.randint(40, 160), random.randint(40, 160)
        rect = dwg.rect(insert=(-2, -30), size=(4, 60), fill="rgb(0,0,0)", fill_opacity=0.2)
        rect.rotate(angle, center=(0, 0))
        tile.add(dwg.g(transform=f"translate({x},{y})").add(rect))

    # Dot garnishes
    for _ in range(random.randint(0, 3)):
        x, y = random.randint(40, 160), random.randint(40, 160)
        dot = dwg.circle(center=(x, y), r=4, fill="rgb(0,0,0)", fill_opacity=0.2)
        tile.add(dot)

    # Half-moon
    if random.random() < 0.6:
        center_x, center_y = random.randint(80, 120), random.randint(80, 120)
        base_fill, base_opacity = random_green()
        tile.add(dwg.path(
            d=f"M {center_x} {center_y} a20,20 0 1,0 40,0 a20,20 0 1,0 -40,0 z",
            fill=base_fill,
            fill_opacity=base_opacity,
            transform=f"rotate({random.choice([45, 60, 120, 135])},{center_x},{center_y})"
        ))

    return tile

def generate_grid(grid_size=4, spacing=20, filename="canape_grid.svg"):
    full_size = (canvas_size + spacing) * grid_size - spacing
    dwg = svgwrite.Drawing(filename=filename, size=(full_size, full_size))
    dwg.add(dwg.rect(insert=(0, 0), size=(full_size, full_size), fill=background_color, fill_opacity=1))

    for row in range(grid_size):
        for col in range(grid_size):
            tile = generate_tile(dwg)
            x_offset = col * (canvas_size + spacing)
            y_offset = row * (canvas_size + spacing)
            tile_group = dwg.g(transform=f"translate({x_offset},{y_offset})")
            tile_group.elements.extend(tile.elements)
            dwg.add(tile_group)

    dwg.save()
    print(f"Saved: {filename}")

# Generate your 4x4 grid
generate_grid(grid_size=4, filename="canape_grid_4x4.svg")