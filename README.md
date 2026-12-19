# jujimeizuo's Notebook<br/>狙击美佐的笔记本

我的笔记本模版根据[@鹤翔万里](https://github.com/TonyCrane/)，修改自[https://github.com/TonyCrane/note](https://github.com/TonyCrane/note);

用 mkdocs 搭的一个比较粗糙的在线公开笔记本

## 更新网站字体

`docs/assets/fonts/` 包含从 Maple Mono NF 和霞鹜文楷屏幕阅读版裁剪的 WOFF2 字体，分别附有 OFL 许可文件。常规 MkDocs 构建直接使用这些文件，新增字符缺字时会回退到系统字体。

如需更新字形覆盖范围，可按以下步骤重新生成字体。`../../cdn` 指向包含 `maple/files/` 和 `lxgw/files/` 的 CDN 源文件目录。

```bash
python -m pip install 'fonttools[woff]'
mkdocs build
python tools/subset_fonts.py ../../cdn
mkdocs build
```

# Acknowledgement

[@鹤翔万里](https://github.com/TonyCrane/)。

# LICENSE

Licensed under [CC-BY-4.0 license](https://github.com/jujimeizuo/note/blob/master/LICENSE), same as the upstream's [license](https://github.com/TonyCrane/note/blob/master/LICENSE).