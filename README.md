# 圣诞树 · Christmas Tree

一个可定制的交互式 3D 圣诞树礼物网站。客户发照片 + 收礼人名字，做成一个专属链接，收礼人打开就是一棵挂着照片的圣诞树。

在线演示：https://christmas-tree.deed.page/（自定义域名：https://22022ai.xyz/）

## 文件

| 文件 | 说明 |
|---|---|
| `index.html` | 圣诞树主页面（单文件，Three.js 3D，可直接部署）。里面已带 8 张示例照片，换成自己的照片即可用 |
| `build_client.py` | 给每个客户生成专属版本的脚本（换照片 + 改收礼人名字 + 隐藏上传按钮） |
| `panel.html` | 圣诞树管理面板（静态页）：汇总所有圣诞树链接，一点复制网址、一点直接看树，预留了接定制的位置 |

## 怎么用

### 直接部署主站

把 `index.html` 发到任意静态托管（比如 [deed.page](https://deed.page)），得到一个链接就能用。

用 deed.page 部署：

```bash
curl -T index.html "https://deed.page/v1/sites?slug=christmas-tree&ref=muse" \
  -H "X-Client: Muse" -H "Authorization: Bearer <你的 token>"
```

### 给客户做专属版

```bash
python3 build_client.py \
  --photos 照片1.jpg 照片2.jpg 照片3.jpg \
  --captions "短句1" "短句2" "短句3" \
  --name 收礼人名字 \
  --out 客户版.html
```

再把 `客户版.html` 发到一个新的 slug（比如 `christmas-tree-01`），就是这个客户的专属链接。

### 管理面板

打开 `panel.html`，能看到所有圣诞树的链接，点一下复制网址，点一下直接看树。下面留了接定制的位置，按编号往下开新站就行。

## 功能

- 双指捏合缩放圣诞树本身（放大看照片细节），放大后单指照样能旋转
- 单指拖动旋转视角，滚轮缩放
- 点照片卡片放大看，点空白处回到整棵树
- 雪花、浪漫氛围、邀请页（同意进入 / 拒绝有俏皮回复）
- 背景音乐 Jingle Bells，点“同意”就开始播，右下角 dock 里可以开关
- 客户版隐藏上传按钮，收礼人只能看不能改（防转卖）
- 照片 8 张最好看，最多 12 张

## 注意

- `index.html` 里的 8 张照片是示例，正式用请换成客户自己的照片
- 微信里打不开是正常的：微信内置浏览器跑不动 3D，又限制国外域名。让收件人点右上角 `···`，选“在浏览器打开”
- 部署到 deed.page 需要 token，token 丢了站就改不了，请备份好

## License

MIT
