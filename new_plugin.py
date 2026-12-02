#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tạo plugin mới từ mẫu LU NAMNION và đóng gói thành .rbz

Cách dùng:
    python3 new_plugin.py <ten_file_khong_dau> "<Tên hiển thị>" ["<Mô tả ngắn>"]
Ví dụ:
    python3 new_plugin.py ke_nan_cheo "Kệ nan chéo" "Tạo kệ nan chéo 45 độ"
Kết quả: thư mục dist/<ten_file>.rbz (cài bằng Extension Manager)
"""
import os, re, shutil, sys, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    slug = sys.argv[1].strip().lower()
    ten  = sys.argv[2].strip()
    mota = sys.argv[3].strip() if len(sys.argv) > 3 else ten
    if not re.fullmatch(r'[a-z][a-z0-9_]*', slug):
        sys.exit('Tên file chỉ gồm a-z, 0-9, dấu gạch dưới, không dấu, không khoảng trắng.')
    module = ''.join(p.capitalize() for p in slug.split('_'))
    rep = {'{{SLUG}}': slug, '{{MODULE}}': module,
           '{{TEN}}': ten.replace("'", "’"), '{{MO_TA}}': mota.replace("'", "’")}

    out = os.path.join(HERE, 'dist'); build = os.path.join(out, '_build')
    shutil.rmtree(build, ignore_errors=True)
    os.makedirs(os.path.join(build, slug))
    # copy + thay chỗ trống
    for src, dst in [('mau_plugin.rb', slug + '.rb'),
                     ('mau_plugin/main.rb', slug + '/main.rb')]:
        txt = open(os.path.join(HERE, src), encoding='utf-8').read()
        for k, v in rep.items(): txt = txt.replace(k, v)
        open(os.path.join(build, dst), 'w', encoding='utf-8').write(txt)
    shutil.copytree(os.path.join(HERE, 'mau_plugin', 'icons'),
                    os.path.join(build, slug, 'icons'))

    rbz = os.path.join(out, slug + '.rbz')
    with zipfile.ZipFile(rbz, 'w', zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(build):
            for f in files:
                p = os.path.join(root, f)
                z.write(p, os.path.relpath(p, build))
    # giữ lại thư mục nguồn để chỉnh sửa tiếp
    src_dir = os.path.join(out, slug + '_src')
    shutil.rmtree(src_dir, ignore_errors=True)
    shutil.move(build, src_dir)
    print('Đã tạo:', rbz)
    print('Thư mục nguồn (sửa code ở đây):', src_dir)

main()
