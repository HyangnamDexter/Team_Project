"""검토 미리보기의 전체 영상 보존과 원본 좌표 박스 투영을 검증한다."""
import cv2
import numpy as np
import pytest

from ui.review_preview import box_preview


@pytest.mark.parametrize("shape", [(64, 64), (2000, 1000), (500, 2000), (1303, 2901)])
def test_full_image_is_fitted_without_crop_and_box_keeps_original_coordinates(shape):
    rows, cols = shape
    image = np.linspace(0, 255, rows * cols).reshape(shape).astype(np.uint8)
    original = image.copy()
    box = {"xmin": cols * .25, "ymin": rows * .25, "xmax": cols * .75, "ymax": rows * .75}
    preview = box_preview(image, box, "#ffe34d")
    height, width = preview.shape[:2]
    assert height <= 480 and width <= 1024
    assert abs(width / height - cols / rows) < .01
    # 네 모서리를 포함한 영상 전체가 유지돼, 가운데만 잘리는 현상이 없는지 확인한다.
    fitted = cv2.resize(image, (width, height), interpolation=cv2.INTER_AREA)
    np.testing.assert_array_equal(preview[0, 0], [fitted[0, 0]] * 3)
    np.testing.assert_array_equal(preview[-1, -1], [fitted[-1, -1]] * 3)
    x, y = round(box["xmin"] * width / cols), round(box["ymin"] * height / rows)
    np.testing.assert_array_equal(preview[y, x], [255, 227, 77])
    np.testing.assert_array_equal(image, original)


def test_preview_box_clips_at_image_edges_without_changing_input():
    image = np.full((60, 80), 128, dtype=np.uint8)
    box = {"xmin": -10, "ymin": -5, "xmax": 100, "ymax": 90}
    preview = box_preview(image, box, "#459dff")
    for point in [(0, 0), (0, 79), (59, 0), (59, 79)]:
        np.testing.assert_array_equal(preview[point], [69, 157, 255])
    np.testing.assert_array_equal(preview[30, 40], [128, 128, 128])
    assert np.all(image == 128)
