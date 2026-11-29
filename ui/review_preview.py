"""검토용 읽기 전용 미리보기: 영상 전체와 선택한 박스를 하나의 이미지로 만든다."""
import cv2


def box_preview(image, box, color, *, max_width=1024, max_height=480):
    rows, cols = image.shape
    scale = min(1.0, max_width / cols, max_height / rows)
    width, height = max(1, round(cols * scale)), max(1, round(rows * scale))
    full_image = (cv2.resize(image, (width, height), interpolation=cv2.INTER_AREA)
                  if (width, height) != (cols, rows) else image)
    # 변환 결과는 별도 배열이므로 윈도우 영상이나 원본 픽셀을 수정하지 않는다.
    preview = cv2.cvtColor(full_image, cv2.COLOR_GRAY2RGB)
    rgb = tuple(int(color[i:i + 2], 16) for i in (1, 3, 5))

    def point(x, y):
        return (max(0, min(width - 1, round(x * width / cols))),
                max(0, min(height - 1, round(y * height / rows))))

    cv2.rectangle(preview, point(box["xmin"], box["ymin"]),
                  point(box["xmax"], box["ymax"]), rgb, 2)
    return preview
