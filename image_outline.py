import cv2
import numpy as np
import json
import os


def generate_assets(input_path, output_dir, min_area=1000):
    os.makedirs(output_dir, exist_ok=True)

    # 1. 读取图片
    img = cv2.imread(input_path)
    h, w = img.shape[:2]

    # 2. 灰度
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 3. 边缘检测
    edges = cv2.Canny(gray, 40, 120)

    # 4. 加粗线条（确保闭合）
    kernel = np.ones((3, 3), np.uint8)
    edges = cv2.dilate(edges, kernel, iterations=2)
    edges = cv2.erode(edges, kernel, iterations=1)

    # 5. 生成线稿（黑线白底）
    outline = cv2.bitwise_not(edges)
    cv2.imwrite(f"{output_dir}/outline.png", outline)

    # 6. 反转用于分割（白=区域）
    binary = outline.copy()

    # 7. 连通域分析
    num_labels, labels = cv2.connectedComponents(binary)

    print(f"原始区域数: {num_labels}")

    # 8. 过滤小区域
    region_map = np.zeros_like(labels, dtype=np.int32)
    new_id = 1
    region_info = {}

    for label in range(1, num_labels):
        mask = (labels == label)
        area = np.sum(mask)

        if area < min_area:
            continue

        # 计算平均颜色
        pixels = img[mask]
        mean_color = np.mean(pixels, axis=0)  # BGR

        b, g, r = mean_color

        region_map[mask] = new_id

        region_info[new_id] = {
            "id": int(new_id),
            "color": [int(r), int(g), int(b)]
        }

        new_id += 1

    print(f"过滤后区域数: {new_id - 1}")

    # 9. 保存 region_map（彩色图）
    # 创建彩色region_map，每个区域使用对应的颜色
    region_map_img = np.zeros_like(img)

    for region_id in region_info:
        mask = (region_map == region_id)
        color = region_info[region_id]["color"]  # RGB格式
        r, g, b = color
        region_map_img[mask] = [b, g, r]  # 转换为BGR格式

    cv2.imwrite(f"{output_dir}/region_map.png", region_map_img)

    # 10. 保存原图
    cv2.imwrite(f"{output_dir}/original.png", img)

    # 11. 生成 config.json
    config = {"width": w, "height": h, "regions": list(region_info.values())}

    with open(f"{output_dir}/config.json", "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2)

    print("✅ 素材生成完成！")


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 3:
        print("使用方法: python image_outline.py <输入图片路径> <输出目录> [最小区域面积]")
        print("示例: python image_outline.py test.jpg output 100")
    else:
        input_path = sys.argv[1]
        output_dir = sys.argv[2]
        min_area = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
        generate_assets(input_path, output_dir, min_area)
