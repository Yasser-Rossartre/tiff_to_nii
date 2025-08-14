#!/usr/bin/env python
# -*- coding: utf-8 -*-
#Made by Thinker1914
# ヾ(≧▽≦*)o
import argparse
from glob import glob
import os
from pathlib import Path
import sys

from PIL import Image
import nibabel as nib
import numpy as np
# 将工作目录切换到脚本所在目录
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def arg_parser():
    parser = argparse.ArgumentParser(description='将2D tif图片合并为3D图像')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--data_dir', type=str,
                        help='默认tiff目录路径', default='./data')
    group.add_argument('--tif_3d_file', type=str,
                        help='处理单个tif文件(3D)')
    group.add_argument('--tif_2d_dir', type=str,
                        help='处理一组tif文件(2D)')
    parser.add_argument('--out_dir', type=str,
                        help='输出对应nii文件的目录路径', default='./output')
    parser.add_argument('-a', '--axis', type=int, default=0,
                        help='堆叠2D图片的轴')
    parser.add_argument('--print_args', action='store_true', help='打印获得的参数')
    return parser

def transfer_3d(img_path,args):
    with Image.open(img_path) as img:
        # 检查是否为多帧TIFF文件
        if not hasattr(img, 'n_frames') or img.n_frames <= 1:
            raise ValueError(f"文件 {img_path} 不是三维TIFF文件（n_frames <= 1）")
        # 遍历每一页
        pages=[]
        for page in range(img.n_frames):
            page = np.asarray(img.seek(page) or img).astype(np.float32).squeeze()
            pages.append(page)
    #因为nii文件除了图像本身，还有头信息，头信息的缺失会导致其逆时针旋转90度，所以要手动矫正
    pages = [np.rot90(page, k=-1) for page in pages]
    # 沿指定轴堆叠所有图片
    img = np.stack(pages, axis=args.axis)
    # 保存为NIfTI格式文件
    out_name = os.path.splitext(os.path.basename(os.path.normpath(img_path)))[0] + '.nii.gz'
    nib.Nifti1Image(img, None).to_filename(os.path.join(args.out_dir, out_name))
    print(f"输出NIfTI文件: {out_name}, 形状: {img.shape}")
    return 0

def transfer_2d(dir_path, args):
    img_dir = Path(dir_path)
    fns = sorted([str(fn) for fn in img_dir.glob('*.tif*')])
    imgs = []
    for fn in fns:
        # 读取图片并转换为float32类型的numpy数组
        img = np.asarray(Image.open(fn)).astype(np.float32).squeeze()
        imgs.append(img)
        
    # 因为nii文件除了图像本身，还有头信息，头信息的缺失会导致其逆时针旋转90度，所以要手动矫正
    imgs = [np.rot90(img, k=-1) for img in imgs]
    # 沿指定轴堆叠所有图片
    img = np.stack(imgs, axis=args.axis)
    # 保存为NIfTI格式文件
    out_name = os.path.splitext(os.path.basename(os.path.normpath(dir_path)))[0] + '.nii.gz'
    nib.Nifti1Image(img, None).to_filename(os.path.join(args.out_dir, out_name))
    print(f"输出NIfTI文件: {out_name}, 形状: {img.shape}")
    return 0


def main():
    try:
        args = arg_parser().parse_args()
        if args.data_dir:
            img_dir = Path(args.data_dir)
            fns = sorted([str(fn) for fn in img_dir.glob('*.tif*')])
            folders = [str(folder) for folder in img_dir.iterdir() if folder.is_dir()]

            if not fns and not folders:
                raise ValueError("未找到任何tif文件或子文件夹，请检查数据目录。")
            if not fns:
                print("提示：未找到3D tif文件，仅处理2D文件夹。")
            else:
                for fn in fns:
                    transfer_3d(fn, args)

            if not folders:
                print("提示：未找到2D tif文件夹，仅处理3D文件。")
            else:
                for folder in folders:
                    transfer_2d(folder, args)

        elif args.tif_2d_dir:
            img_dir = Path(args.tif_2d_dir)
            fns = sorted([str(fn) for fn in img_dir.glob('*.tif*')])
            if not fns:
                print("提示：未找到2D tif文件，请检查路径")
            else:
                for fn in fns:
                    transfer_2d(fn, args)
        elif args.tif_3d_file:
            img_dir = Path(args.tif_3d_file)
            fns = sorted([str(fn) for fn in img_dir.glob('*.tif*')])
            if not fns:
                print("提示：未找到3D tif文件，请检查路径")
            else:
                for fn in fns:
                    transfer_3d(fn, args)
        else:
            raise ValueError("请指定有效的数据输入参数（--data_dir, --tif_2d_dir 或 --tif_3d_file）")
        return 0
    except Exception as e:
        print(e)
        return 1

if __name__ == "__main__":
    sys.exit(main())