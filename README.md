# 图片线框提取和黑白填充项目

## 项目简介

本项目用于将图片的线框用黑色描绘出来，其他部分用白色填充，同时可以生成游戏素材用于移动端色块填充小游戏。

## 功能特点

1. **图片线框提取**：使用OpenCV的Canny边缘检测算法提取图片的线框
2. **黑白填充**：将线框用黑色描绘出来，其他部分用白色填充
3. **游戏素材生成**：生成线框图、区域映射图、原始图片和配置文件，用于移动端色块填充小游戏
4. **区域过滤**：可以过滤掉小区域，使游戏更加易于操作
5. **耗时记录**：记录处理耗时，方便性能优化

## 使用方法

### 命令行参数

```bash
python image_outline.py <输入图片路径> <输出目录> [最小区域面积]
```

### 示例

```bash
python image_outline.py ele.jpeg ele_output 600
python image_outline.py test.jpg test_output 600
```

### 参数说明

- **输入图片路径**：要处理的图片路径
- **输出目录**：生成的素材保存的目录
- **最小区域面积**：可选参数，过滤掉小于该面积的区域，单位为像素，默认值为1000

## 生成的文件

1. **outline.png**：线框图（黑线白底）
2. **region_map.png**：彩色区域映射图（使用config中的精确RGB颜色）
3. **original.png**：原始图片
4. **config.json**：包含区域颜色信息的配置文件

## 技术栈

1. **Python**：项目的主要开发语言
2. **OpenCV**：用于图片处理和边缘检测
3. **NumPy**：用于数值计算和数组操作
4. **JSON**：用于配置文件的存储和读取

## 性能优化

1. **区域过滤**：过滤掉小区域，减少计算量和内存占用
2. **算法优化**：使用高效的算法和数据结构，提高处理速度
3. **并行处理**：使用多线程或多进程并行处理图片，提高处理速度

## 移动端使用

### Android

```java
// 读取配置文件
String json = new String(Files.readAllBytes(Paths.get("assets_config.json")));
JSONArray regions = new JSONArray(json);

// 加载图片
Bitmap outline = BitmapFactory.decodeResource(getResources(), R.drawable.outline);
Bitmap regionMap = BitmapFactory.decodeResource(getResources(), R.drawable.region_map);

// 处理点击
canvas.drawBitmap(outline, 0, 0, null);
```

### iOS

```swift
// 读取配置文件
if let path = Bundle.main.path(forResource: "assets_config", ofType: "json") {
    let data = try Data(contentsOf: URL(fileURLWithPath: path))
    let regions = try JSONSerialization.jsonObject(with: data, options: []) as! [[String: Any]]
}

// 加载图片
let outline = UIImage(named: "outline.png")
let regionMap = UIImage(named: "region_map.png")

// 处理点击
imageView.image = outline
```

## 注意事项

1. **图片格式**：支持JPG、PNG等常见图片格式
2. **图片大小**：建议使用分辨率适中的图片，过大的图片会增加处理时间和内存占用
3. **区域过滤**：最小区域面积的设置需要根据图片的分辨率和内容进行调整
4. **性能优化**：对于较大的图片，可以使用并行处理和算法优化来提高处理速度

## 许可证

本项目采用MIT许可证，详见LICENSE文件。