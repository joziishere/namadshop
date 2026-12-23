# -*- coding: utf-8 -*-
"""Downloads and optimises every local image used by the Namad static site."""
import concurrent.futures as cf
import io, json, os, sys, time, urllib.request
from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TMP = os.path.join(ROOT, '_tmp', 'raw')
os.makedirs(TMP, exist_ok=True)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'

PRODUCTS = {
 58: '2026/9/8/1ae347added844afb1ae71857d39d4a5.jpg', 59: '2026/9/8/cfb56330336740b688db0fbd8c31aa21.jpg',
 60: '2026/9/8/e3d93844fc2746b18b83c50e228d6aea.jpg', 61: '2026/9/8/5953f069b4ce46b1b818871b73744599.jpg',
 63: '2026/9/8/e69528d4d036419587f39f84d49927b2.jpg', 66: '2026/9/8/5c295f6eebfc48159fb5504ad301d084.jpg',
 39: '2026/5/13/ebb11fd725b2410ca7bbd60cfe35eefe.jpg', 45: '2026/5/13/06e0c1e029bc47ad99f98f239f0ad513.jpg',
 47: '2026/6/7/d1fa1e495cd44c17b00f41db432910e0.jpg', 54: '2026/6/7/9dffd68e13c84f23bfd3b6a0669aef92.jpg',
 26: '2026/4/12/6dc3c2f068ab44edb80063664e2adb66.jpg', 48: '2026/6/7/22d39db5fc74418f9282c17b9ba87a1e.jpg',
 53: '2026/6/7/81b19a072da04a8a812c682bb44539f3.jpg', 35: '2026/5/9/fd3509c2eb93493fb1456a429ffb6f35.webp',
 43: '2026/5/13/63645ebb13a54aa5bf1c48399c44ba7d.jpg', 55: '2026/7/29/5d00878f959a48bd97ae327b36cfa0ee.jpeg',
 28: '2026/4/12/ebc26db964d14f1cb589108c735dabf8.jpg', 41: '2026/5/13/3842672c6404462893a54ae988ab560d.jpg',
 46: '2026/6/7/926005ab69764dc3974bdd0aa30b2fd8.jpg', 50: '2026/6/7/b501975b326e42fb9f00ad747dab6256.jpg',
 24: '2026/4/12/6b6e02c7985644588a826f3562e22f2f.jpg', 37: '2026/5/13/71ffaecbe1f94a34b06f2c885e0e1496.jpg',
 49: '2026/6/7/1e649386ef2f48a4bf0576e5f61748b3.jpg', 51: '2026/6/7/03341a57691e4c82939471e0ef280444.jpg',
 40: '2026/5/13/9e8474ab38e24a26a4635c9e7cd8b37d.jpg', 42: '2026/5/13/73051c061c9a4ab59bf5eb7a71cc83a4.jpg',
 67: '2026/9/8/6063d2145af4481c896b58c8ed8c3ffc.jpg', 44: '2026/5/13/123e9d3f66e640a7911677867c2da224.jpg',
 62: '2026/9/8/af027349b6e74bc2900ecf9e49310769.jpg',
}

PIN = {
 '001':'9966cd65bf8583870fadc9543fa989e8','002':'00d0705aba60ee4be26e642189853090','003':'d7b0a94a8fae6e4faf12913f35e09730',
 '004':'b60dc98a8578c20e839479c16e41bd71','005':'2ffa7e934f13388ba68d0bc99f5bfdb3','006':'55e2a97b0bb1498703527b56e993e560',
 '007':'5f4f3fad9182185a72a40a4ffde7f699','008':'06cb013c0f9c79f43431f4f536c4b56c','009':'7f956f373a6f8f1f2dc73c61f89baa57',
 '010':'ece45e9f25f857e4ceacad8257bd92ea','011':'d6253eb1f0f7b9132d43f06d6ada14d8','012':'891c4ce5fcce9689cf3c27b2d5578393',
 '013':'8416d4e6d8152746f3ce20e9705a935e','014':'32b8124f82cf8b6f1d14eecab07907be','015':'a2a755959bd49e3b2a8882536319166d',
 '016':'7512a73bf45e3aa88a256e727a6f19a4','017':'a5172dfe15eb6ef7c2848afd665dff01','018':'49cfb366664cf182507c02ce480d947d',
 '019':'a073c853f591aa62b71c39769cd62c05','020':'4055630ff3192496fff898106e37e128','021':'0194e87f780c41d583991848e91c2312',
 '022':'3f5b3c2422bd71952f8bb54d2b0fce8f','023':'ab031534f1bc96739d95069fee3901bd','024':'6b33e11aee5d3b89a253c83ad02f063c',
 '025':'1346e73b76079ccee23da8ee865fdb39','026':'a5be11bd5cf9ea9383727b27df43429a','027':'3a524f832ae645b77c773f0bf98d78a1',
 '028':'674c23912f9905c916785fa9eeebd550','029':'14a441ebbf631eadf551b93567407f63','030':'0e856c6de6156236eb73fd354d824c6f',
 '031':'64f90abad76888541f7733c364278ad4','032':'dc4a26fc953f308cb7a9d5f95ee57fbd','033':'dd181d0c37c8bdf36e8b357fb0510f6a',
 '034':'db8bf8c35472783f2443e4aa45bce693','035':'5a8638527fa21aada6ad541486b6c133','036':'ad7da062350d65fb5d7a9b71d22807c1',
 '037':'4e08c6c4e353ea16de03719ece49df31','038':'cff1b35c3f8e859f838d245dcbaa0dad','039':'aa4c0888a94c6fb375e43e80879762e9',
 '040':'25771b8243a4e28b7cf2d27c5b0635e4','041':'d9e4194055a2f1a899456a1783845b87','042':'94eed5987e71bb0bc479af5f583d019d',
 '043':'4b56f514275531956746ef337812db11','044':'aa05862e9f84cb30a26600cfaa31c297','045':'bdacce6253e1839aacb3073f328fbb17',
 '046':'1c5790fe734117ea9e54af67dd15266a','047':'8bea78f44aaaf462349e7fb9754cdc63','048':'0059d3a1a42ca5a8f198b6c847e0aa0d',
 '049':'e4241eb0623c1c14c76c088a3665acb4','050':'c2cd953613b5816817ecbcacec906f5b','051':'35e5aa5d6180b9c212be0b402b1a8a17',
 '052':'1b0afbce5fe6a3e80d2bd3140dd88514','053':'06fd9dabdaec0f8d95ab0ee86e74880b','054':'760faa8086afb8c9d2d5c93715db4ec0',
 '055':'9a07cb38ff09583916aeb1e2b87f02b5','056':'879e6e531b3fb5c5b35faba7b89b737d','057':'c927a632e00421f5900a1fb207388792',
 '058':'5a264a5ea0871a8384bcf63d7cd7e7de','059':'cd52b1a9fc063f9beb25b79726fa85ce','060':'fe6f72a9cbc0b985efd7914ff76ec4d7',
 '061':'ebfba6fbb2df0b9977bbf80b4e6a2116',
}

def fetch(url, tries=4):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'image/avif,image/webp,image/*,*/*;q=0.8', 'Referer': 'https://namad.shop/'})
            with urllib.request.urlopen(req, timeout=40) as r:
                data = r.read()
            if len(data) < 1500: raise ValueError('tiny response %d' % len(data))
            return data
        except Exception as e:
            last = e; time.sleep(1.2 + i)
    raise last

def process(item):
    kind, key, url, outdir, maxw, quality, prefix = item
    raw = os.path.join(TMP, f'{prefix}{key}.raw')
    try:
        if not os.path.exists(raw):
            data = fetch(url)
            open(raw, 'wb').write(data)
        im = Image.open(raw)
        im.load()
        im = ImageOps.exif_transpose(im)
        w, h = im.size
        if w > maxw:
            nh = round(h * maxw / w)
            im = im.resize((maxw, nh), Image.LANCZOS)
        if im.mode in ('RGBA', 'LA', 'P'):
            im = im.convert('RGBA'); ext = '.webp'
        else:
            im = im.convert('RGB'); ext = '.webp'
        dst = os.path.join(outdir, f'{prefix}{key}{ext}')
        im.save(dst, 'WEBP', quality=quality, method=6)
        return (kind, str(key), True, im.size, os.path.getsize(dst), None)
    except Exception as e:
        return (kind, str(key), False, None, 0, repr(e))

def main():
    jobs = []
    pd = os.path.join(ROOT, 'assets', 'images', 'products'); os.makedirs(pd, exist_ok=True)
    for pid, path in PRODUCTS.items():
        jobs.append(('product', pid, 'https://file.namad.shop/Media/' + path, pd, 1100, 82, 'p-'))
    qd = os.path.join(ROOT, 'assets', 'images', 'pinterest'); os.makedirs(qd, exist_ok=True)
    for key, h in PIN.items():
        url = f'https://i.pinimg.com/736x/{h[:2]}/{h[2:4]}/{h[4:6]}/{h}.jpg'
        jobs.append(('pin', key, 'https://wsrv.nl/?url=' + url.replace('https://','') + '&output=jpg&w=900', qd, 900, 78, 'p-'))
    results = []
    with cf.ThreadPoolExecutor(max_workers=8) as ex:
        for r in ex.map(process, jobs):
            results.append(r)
            if not r[2]: print('FAIL', r[len(r)-1] if False else r)
    meta = {}
    for kind, key, ok, size, nbytes, err in results:
        if ok:
            meta[f'{kind}:{key}'] = {'w': size[0], 'h': size[1], 'bytes': nbytes}
        else:
            print('FAILED', kind, key, err)
    json.dump(meta, open(os.path.join(ROOT, '_tmp', 'image_meta.json'), 'w'), indent=1)
    print('OK', len(meta), 'of', len(jobs))
    for k, v in sorted(meta.items()):
        if k.startswith('product'): print(k, v)
if __name__ == '__main__':
    main()
