"""Reproducible asset download/optimization; all outputs remain in project on D."""
from pathlib import Path
import urllib.request,json
from PIL import Image,ImageOps,ImageDraw
ROOT=Path(__file__).resolve().parents[1]
DATA=[
('courtyard','photo-1582268611958-ebfd161ef9cf','b_79nOqf95I','Florian Schmidinger','florian-schmidinger','https://unsplash.com/es/fotos/casa-moderna-con-piscina-y-patio-b_79nOqf95I','Courtyard Residence','hero, collection, detail, closing','Low modern glass pavilion opening onto a pool and terrace',(0.52,0.48)),
('grove','photo-1771065999704-e133689927d0','jeRoje2scas','Jeroen Overschie','jeroen-overschie','https://unsplash.com/photos/modern-cabin-with-large-windows-in-a-forest-setting-jeRoje2scas','Grove House','collection, detail, approach','Compact curved timber cabin in a quiet woodland clearing',(0.69,0.47)),
('pavilion','photo-1513584684374-8bab748fbf90','yFV39g6AZ5o','Stephan Bechert','stephan-bechert','https://unsplash.com/photos/landscape-photo-of-2-storey-house-yFV39g6AZ5o','Pavilion Villa','collection, detail, closing','Two-storey Bauhaus-style house with warm windows in snowy blue dusk',(0.48,0.5)),
('skyline','photo-1774716925810-e923c8206ed5','NqIScyTd3NQ','Lukáš Parničan','lukas-parnican','https://unsplash.com/photos/modern-living-room-with-white-entertainment-unit-and-tv-NqIScyTd3NQ','Skyline Apartment','collection, detail, living','Minimalist apartment living room with white cabinetry and natural light',(0.45,0.5)),
('skyline-kitchen','photo-1774716925788-5c4fc543d688','lARQpTdFM-s','Lukáš Parničan','lukas-parnican','https://unsplash.com/photos/modern-white-kitchen-with-built-in-appliances-and-island-seating-lARQpTdFM-s','Skyline Apartment','detail, living','White apartment kitchen with fitted appliances and island seating',(0.5,0.5)),
('skyline-bath','photo-1774716925765-d55848d8b157','EOlTxb9ZGAg','Lukáš Parničan','lukas-parnican','https://unsplash.com/photos/a-modern-corner-bathtub-with-a-small-plant-EOlTxb9ZGAg','Skyline Apartment','detail, living','Corner bathtub with a small plant in the same apartment',(0.5,0.55)),
('landscape','photo-1524435497396-7bc897fa8d97','4Pzn4SBYKIg','Dave Hoefler','dave-hoefler','https://unsplash.com/photos/forest-lake-near-on-mountain-4Pzn4SBYKIg',None,'location, philosophy','Misty river and woodland below Mount Si in Snoqualmie',(0.5,0.6)),
('material','photo-1750056661722-8381f9012079','v8o8Fvxxnto','Ingmar (@visualsbying)','g','https://unsplash.com/photos/concrete-wall-texture-is-seen-up-close-v8o8Fvxxnto',None,'materials, philosophy, approach','Close-up of pale textured concrete with natural imperfections',(0.5,0.5)),
('interior','photo-1554995207-c18c203602cb','L7EwHkq1B2s','Kara Eads','kara-eads','https://unsplash.com/photos/living-room-L7EwHkq1B2s',None,'editorial interior inspiration, approach','Warm living room with leather sofa, plants and timber floor',(0.5,0.5))]

def main():
    manifest=[]
    originals=ROOT/'source/originals'; output=ROOT/'frontend/assets/images'
    output.mkdir(parents=True,exist_ok=True)
    for stem,pid,uid,creator,slug,source,prop,section,alt,focal in DATA:
        url=f'https://images.unsplash.com/{pid}?ixlib=rb-4.1.0&q=85&fm=jpg&crop=entropy&cs=srgb&dl={slug}-{uid}-unsplash.jpg'
        path=originals/f'{stem}-full.jpg'
        if not path.exists():
            path.write_bytes(urllib.request.urlopen(url,timeout=60).read())
        im=ImageOps.exif_transpose(Image.open(path)).convert('RGB')
        variants=[]
        for width in (640,1200,1920):
            w=min(width,im.width); h=round(im.height*w/im.width)
            resized=im.resize((w,h),Image.Resampling.LANCZOS)
            target=output/f'{stem}-{width}.webp'; resized.save(target,quality=85,method=6)
            variants.append({'path':str(target.relative_to(ROOT)).replace('\\','/'),'width':w,'height':h,'bytes':target.stat().st_size})
        # Mobile art-directed 3:4 view around the recorded architectural focal point.
        mobile=ImageOps.fit(im,(640,854),Image.Resampling.LANCZOS,centering=focal)
        mp=output/f'{stem}-mobile.webp';mobile.save(mp,quality=85,method=6)
        variants.append({'path':str(mp.relative_to(ROOT)).replace('\\','/'),'width':640,'height':854,'bytes':mp.stat().st_size,'crop':'3:4 focal-point crop'})
        manifest.append({'id':stem,'sourceUrl':source,'creator':creator,'downloadUrl':url,'downloadDate':'2026-11-29','license':'Unsplash License','licenseUrl':'https://unsplash.com/license','commercialUsePermission':'Yes, copyright license permits commercial use; no endorsement or ownership implied','attributionRequired':False,'thirdPartyRights':'No model/property release documentation supplied. Illustrative design demonstration only; does not imply sale, ownership, endorsement or verified listing. Recognizable brands/artwork are not promoted.','type':'photography','aiGenerated':False,'property':prop,'section':section,'original':{'path':str(path.relative_to(ROOT)).replace('\\','/'),'width':im.width,'height':im.height,'bytes':path.stat().st_size},'variants':variants,'focalPoint':{'x':focal[0],'y':focal[1]},'altText':alt,'modifications':['responsive resize','WebP compression','EXIF and location metadata omitted from distributed images','separate mobile focal crop'],'continuity': 'Same first-home apartment shoot documented in photographer captions' if stem.startswith('skyline') else 'Single-source scene; do not combine with other properties'})
        print(stem,im.size,flush=True)
    (ROOT/'source/asset-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
    sheet=Image.new('RGB',(1200,1000),'#eae6de');draw=ImageDraw.Draw(sheet)
    for i,a in enumerate(manifest):
        im=Image.open(ROOT/a['variants'][1]['path']); tile=ImageOps.fit(im,(380,270))
        x=(i%3)*400;y=(i//3)*330;sheet.paste(tile,(x,y));draw.text((x+10,y+280),a['id'],fill='#111110')
    sheet.save(ROOT/'reports/asset-qa/contact-sheet.jpg',quality=90)
    print('Manifest and contact sheet saved')
if __name__=='__main__': main()
