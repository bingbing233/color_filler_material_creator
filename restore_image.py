import cv2
import numpy as np
import json


def load_config(config_path):
    """加载配置文件"""
    with open(config_path, 'r', encoding='utf-8') as f:
        config = json.load(f)
    return config


def restore_image(outline_path, config_path, output_path):
    """根据线框图和配置文件还原原图"""
    # 加载配置
    config = load_config(config_path)

    # 加载线框图
    outline_img = cv2.imread(outline_path)
    if outline_img is None:
        print(f"无法读取线框图: {outline_path}")
        return

    # 加载原始彩色图
    original_img = cv2.imread(config['original_path'])
    if original_img is None:
        print(f"无法读取原始图: {config['original_path']}")
        return

    # 创建空白画布
    restored_img = np.copy(original_img)

    # 提取边缘
    gray = cv2.cvtColor(outline_img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)

    # 创建边缘掩码
    edge_mask = np.zeros_like(gray)
    edge_mask[edges > 0] = 255

    # 将边缘区域设置为黑色
    restored_img[edge_mask > 0] = [0, 0, 0]

    # 保存结果
    cv2.imwrite(output_path, restored_img)
    print(f"还原完成，结果已保存到: {output_path}")


if __name__ == "__main__":
    import sys
    if len(sys.argv) != 4:
        print("使用方法: python restore_image.py <线框图路径> <配置文件路径> <输出图片路径>")
        print(
            "示例: python restore_image.py game_assets_outline.png game_assets_config.json restored.png"
        )
    else:
        restore_image(sys.argv[1], sys.argv[2], sys.argv[3])
