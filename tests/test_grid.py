import pytest
from PIL import Image
from saudad.palette import load_palette, PALETTE_PATH
from saudad.grid import GridError, read_grid, grid_to_image, image_to_grid

PAL = load_palette(PALETTE_PATH)

def _rows(size=16):
    rows = ["." * size for _ in range(size)]
    rows[2] = rows[2][:3] + "B" + rows[2][4:]
    return rows

def _write(tmp_path, rows):
    p = tmp_path / "g.txt"; p.write_text("\n".join(rows) + "\n"); return p

def test_read_ok(tmp_path):
    rows = read_grid(_write(tmp_path, _rows()), 16, PAL)
    assert rows[2][3] == "B"

def test_wrong_row_length(tmp_path):
    rows = _rows(); rows[4] = rows[4][:15]
    with pytest.raises(GridError) as e:
        read_grid(_write(tmp_path, rows), 16, PAL)
    assert e.value.line == 5

def test_wrong_row_count(tmp_path):
    with pytest.raises(GridError):
        read_grid(_write(tmp_path, _rows()[:15]), 16, PAL)

def test_unknown_char(tmp_path):
    rows = _rows(); rows[1] = rows[1][:6] + "Q" + rows[1][7:]
    with pytest.raises(GridError) as e:
        read_grid(_write(tmp_path, rows), 16, PAL)
    assert (e.value.line, e.value.col) == (2, 7)

def test_scale_nearest():
    img = grid_to_image(_rows(), PAL, scale=2)
    assert img.size == (32, 32)
    assert img.getpixel((6, 4)) == PAL["B"].rgba
    assert img.getpixel((7, 5)) == PAL["B"].rgba

def test_png_roundtrip():
    rows = _rows()
    assert image_to_grid(grid_to_image(rows, PAL), PAL) == rows

def test_near_color_rejected():
    img = grid_to_image(_rows(), PAL)
    img.putpixel((3, 2), (0x2F, 0x6F, 0xE5, 255))
    with pytest.raises(GridError) as e:
        image_to_grid(img, PAL)
    assert "#2f6fe5" in str(e.value) and "B" in str(e.value)

def test_alpha_zero_any_rgb_is_transparent():
    img = grid_to_image(_rows(), PAL)
    img.putpixel((0, 0), (10, 20, 30, 0))
    assert image_to_grid(img, PAL)[0][0] == "."

def test_shadow_hint_when_opaque_shadow_rgb_painted():
    img = grid_to_image(_rows(), PAL)
    img.putpixel((3, 2), (0x10, 0x14, 0x20, 255))
    with pytest.raises(GridError) as e:
        image_to_grid(img, PAL)
    assert "alfa" in str(e.value) and "55" in str(e.value)
