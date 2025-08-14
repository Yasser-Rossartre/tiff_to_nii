# tif to nii

本代码可将`tiff`格式文件（`.tif`）转换为NIfTI volume格式（`.nii.gz`）。

- 我的代码使用 **Python 3.10** 版本，实际运行时至少需要 **Python 3.6** 以及较新的 **numpy**。
- 安装依赖库：
    ```bash
    pip install Pillow nibabel numpy pydicom
    ```

## 使用方法

### 转换三维 `.tif` 文件

指定文件路径，例如转换 `0.tif` 文件：
```bash
python tif_to_nii.py --tif_3d_file ./data/0.tif --out_dir ./output --axis 0
```

### 合并并转换一系列二维 `.tif` 文件为三维 `.nii.gz` 文件

将所有二维 `.tif` 文件放在一个文件夹下，运行：
```bash
python tif_to_nii.py --tif_2d_dir ./data --out_dir ./output --axis 0
```

### 批量转换（支持三维和二维同时转换）

将三维文件和二维文件夹放在同一个文件夹下，例如：
```
data/
├── 3d_1.tif           # 三维tif文件1
├── 3d_2.tif           # 三维tif文件2
├── 2d_dir_1/          # 存放一系列二维tif文件的文件夹
│   ├── slice1.tif
│   ├── slice2.tif
│   └── ...
```
运行命令：
```bash
python tif_to_nii.py --data_dir ./data --out_dir ./output --axis 0
```

> **注意**：`.nii` 文件除了图像本身之外，还包括很多信息，单纯用 `.tif` 文件转换不会得到这些信息，需要手动添加。

本代码参考了 [https://gist.github.com/jcreinhold/dfe43f54b6dfd8bb7e9f293c0007e15d](https://gist.github.com/jcreinhold/dfe43f54b6dfd8bb7e9f293c0007e15d)，并进行了改进。

---

# tif to nii (English Translation)

This code can convert `tiff` format files (`.tif`) to NIfTI volume format (`.nii.gz`).

- The code uses **Python 3.10**; at least **Python 3.6** and a recent version of **numpy** are required.
- Install dependencies:
    ```bash
    pip install Pillow nibabel numpy pydicom
    ```

## Usage

### Convert a 3D `.tif` file

Specify the file path, for example, to convert `0.tif`:
```bash
python tif_to_nii.py --tif_3d_file ./data/0.tif --out_dir ./output --axis 0
```

### Merge and convert a series of 2D `.tif` files into a 3D `.nii.gz` file

Put all 2D `.tif` files in a folder and run:
```bash
python tif_to_nii.py --tif_2d_dir ./data --out_dir ./output --axis 0
```

### Batch conversion (supports both 3D and 2D files)

Place 3D files and 2D folders in the same directory, for example:
```
data/
├── 3d_1.tif           # 3D tif file 1
├── 3d_2.tif           # 3D tif file 2
├── 2d_dir_1/          # Folder containing a series of 2D tif files
│   ├── slice1.tif
│   ├── slice2.tif
│   └── ...
```
Run the command:
```bash
python tif_to_nii.py --data_dir ./data --out_dir ./output --axis 0
```

> **Note**: `.nii` files contain much more information than just the image itself. Converting from `.tif` files alone will not include this extra information; you need to add it manually.

This code refers to [https://gist.github.com/jcreinhold/dfe43f54b6dfd8bb7e9f293c0007e15d](https://gist.github.com/jcreinhold/dfe43f54b6dfd8bb7e9f293c0007e15d) and has been improved.