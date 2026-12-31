from jtex import decode
from preview import artwork_font as font
from PIL import Image,ImageFilter
pages=[
(77,'Turn Order','The leftmost unit at the top of the~screen acts next. Each unit\'s AGI~determines its place in the order.'),
(88,'Move','Select Move to see the tiles you~can reach in blue. Use the cursor~to choose where to move.'),
(68,'Attack','Normal attacks cost no AP. Select~Attack to see your range in red.~Move the cursor to a foe in range~to target it. Yellow tiles show the~area your attack will affect.'),
(127,'Attack Forecast','Choose a target to see your hit~chance and predicted damage.'),
(99,'Facing','After acting, choose which way~to face. Attacks from behind or~the side hit harder and more often.~Keep an eye on nearby enemies.')]
def generate(only=None):
    from regions import regions,solid
    face=font('S')
    def textmask(text):
        mask=Image.new('L',(sum(face[c][1] for c in text),15))
        x=0
        for c in text:
            glyph,width=face[c]
            mask.paste(glyph,(x,0))
            x+=width
        return mask.crop(mask.getbbox())
    tutorials=[f'TutorialWindow_Sample_Window{i:02d}' for i in range(28)]+[f'TutorialWindow_menu_Window{i:02d}' for i in range(6)]
    base=['Common_OPED','Common_storyselect','Common_window','Option_menu','Status_para','Status_common','TutorialWindow_Next','TutorialWindow_Prev','TutorialWindow_Number','Help_talk','Lower_btn','BattleU_menu','Battle_logo','State_common','Status_arts','Common_battleicon']
    for name in list(dict.fromkeys(base+list(regions)+list(solid)+tutorials)):
        if only and name not in only:continue
        im,b,index,offset=decode(name)
        buf=bytearray(b)
        areas=[]
        def label(box,text,color,edge=None,rotate=False,center=True):
            x,y,r,d=box
            w,h=r-x,d-y
            mask=textmask(text)
            if rotate:mask=mask.transpose(Image.ROTATE_270)
            border=int(bool(edge))
            if mask.width>w-2*border or mask.height>h-2*border:
                ratio=min((w-2*border)/mask.width,(h-2*border)/mask.height)
                if name in regions or name in solid:
                    assert ratio>=.51,(name,text,ratio)
                    mask=mask.resize((min(w-2*border,mask.width),min(h-2*border,mask.height)),Image.LANCZOS)
                else:
                    assert ratio>=.66,(text,ratio)
                    mask=mask.resize((round(mask.width*ratio),round(mask.height*ratio)),Image.LANCZOS)
            region=Image.new('L',(w,h))
            region.paste(mask,((w-mask.width)//2 if center else 0,(h-mask.height)//2))
            tile=Image.new('RGBA',(w,h))
            if edge:tile.paste(edge,(0,0,w,h),region.filter(ImageFilter.MaxFilter(3)))
            tile.paste(color,(0,0,w,h),region)
            im.paste(tile,(x,y))
            areas.append(box)
        def button(left,top,right,bottom,title,lit=False,vertical=False):
            box=(left,top,right,bottom)
            bg=im.crop(box)
            for y in range(bg.height):
                for x in range(bg.width):bg.putpixel((x,y),im.getpixel((left+x,top) if vertical else (left,y+top)))
            label(box,title,'white','#c17e23' if lit else '#88451c',vertical)
            im.paste(Image.alpha_composite(bg,im.crop(box)),box)
        if name=='Mapmenu_menu':
            for i in range(2):
                for x,title in [(148,'Base'),(178,'Start'),(208,'Opts')]:
                    button(x+1,14+50*i,x+13,55+50*i,title,i,True)
                button(149,147+50*i,161,173+50*i,'Gear',i,True)
                button(155+49*i,123,191+49*i,134,'Skills',i)
        elif name not in base and name not in tutorials:pass
        elif name=='Common_OPED':
            # The same atlas supplies both route intros and the epilogue.
            captions=[
                (0,0,78,'Sleep...'),(80,0,170,'Masks off,'),
                (0,24,82,'We sleep.'),
                (0,48,120,"At day's end,"),
                (0,72,128,'in our slumber,'),
                (0,96,160,'we find solace.'),
                (0,120,176,'We lie down in faith'),
                (0,144,154,'that it awaits us'),
                (0,168,155,'in another world,'),
                (0,192,216,'like a mirror of our own...'),
                (0,216,192,'the good and bad alike,'),
                (192,0,474,'Even if we forget, something remains.'),
                (192,24,456,"We've carried it with us all our lives."),
                (192,48,441,'How much can we know for sure?'),
                (192,72,376,'Memory. Dreams. Reality.'),
                (382,72,490,'armor cast off,'),
                (192,96,354,'And always will.'),
                (384,96,512,'just as we are.'),
                (192,120,377,'something we can touch.'),
                (383,120,488,'hiding nothing,'),
                (192,144,402,'we leave waking life alone.'),
                (192,168,383,'We lay our feelings bare,')]
            for x,y,r,line in captions:
                box=(x,y,r,y+23)
                label(box,line,'white','#00376e')
            label((220,192,373,226),'"Good morning."','white','#00376e')
        elif name=='Lower_btn':
            for col in range(2):
                for x,y,t in [(0,30,'Back'),(96,0,'Next'),(96,30,'Play'),(96,60,'Start'),(96,90,'Base')]:
                    left=x+48*col
                    button(left+3,y+17,left+44,y+30,t,col)
                y=col*34
                button(199,y+17,240,y+30,'Exit',col)
                button(6,col*60+17,79,col*60+30,'DL Code',col)
        elif name=='Common_battleicon':
            for box,t,bg,fg in [((43,84,77,98),'Guard','#b2f8f4','#006779'),((4,103,34,116),'Party','#b2f8f4','#006779'),((42,103,77,116),'M.Guard','#b2f8f4','#006779'),((85,103,121,116),'Counter','#ffa413','white')]:
                label(box,t,fg)
                tile=Image.new('RGBA',(box[2]-box[0],box[3]-box[1]),bg)
                im.paste(Image.alpha_composite(tile,im.crop(box)),box)
        elif name=='BattleU_menu':
            label((25,28,96,50),'Victory','#ffd883','#713f09')
            label((25,50,96,71),'Defeat','#b1e6fa','#09235c')
        elif name=='Battle_logo':
            for box,t in zip([(0,0,25,23),(26,0,51,23),(52,0,77,23),(78,0,103,23),(104,0,127,23),(0,24,26,46),(27,24,54,46)],['T','u','t','o','r','i','al']):
                label(box,t,'#ffdd83','#3c1b0a')
        elif name=='State_common':
            label((49,56,110,71),'Status','#b8f5fa','#281a13')
        elif name=='Status_arts':
            label((232,18,254,32),'Pwr','#ffe4bc','#73381b')
        elif name=='Common_storyselect':
            label((482,5,506,117),'Select Story','#b8f5fa','#281a13',True)
            for y,x,bg in [(176,399,'#cb6219'),(200,399,'#8a481c'),(232,311,'#b5690d')]:
                for i,title in enumerate(['Tern','Nacht']):
                    start=x+56*i
                    label((start,y,start+53,y+18),title,'white',bg)
        elif name=='Common_window':
            for l,r,title in [(144,174,'Yes'),(176,218,'No')]:
                label((l,2,r,21),title,'#b2510a','white')
            for l,title in [(144,'Yes'),(200,'No')]:
                for y in range(27,42):
                    for x in range(l+5,l+49):im.putpixel((x,y),im.getpixel((l+5,y)))
                bg=im.crop((l+5,27,l+49,42))
                box=(l+5,27,l+49,42)
                label(box,title,'#9c4a24','white')
                im.paste(Image.alpha_composite(bg,im.crop(box)),box)
        elif name=='Option_menu':
            label((134,1,199,18),'Options','#b8f5fa','#281a13')
            for left,right,text in [(83,134,'Select'),(152,202,'Adjust'),(233,256,'Back')]:
                label((left,43,right,57),text,'#dcbe9b')
        elif name=='Status_para':
            for i,text in enumerate(['PATK','PDEF','AATK','ADEF','DEX','AGI','MOV']):
                box=(125,18*i+1,154,18*i+16)
                label(box,text,'#73381b')
                bg=Image.new('RGBA',(29,15),'#eadfd3')
                im.paste(Image.alpha_composite(bg,im.crop(box)),box)
            label((4,90,32,106),'Res','#73381b')
            label((4,108,32,124),'Weak','#73381b')
            label((207,54,233,70),'AI','#73381b')
            label((166,54,205,70),'Gear','#73381b')
        elif name=='Status_common':
            for y in [84,116]:button(4,y,44,y+12,'Back',y==116)
            for i,text in enumerate(['Profile','Affinity','Artes','Stats']):
                label((48,64+i*16,135 if i==0 else 130,78+i*16),text,'#f9e7ce','#431c0e')
            label((138,88,205,103),'Status','#b8f5fa','#281a13')
        elif name=='TutorialWindow_Number':
            label((0,45,51,64),'Back','#ffe4bc','#855505')
            label((56,45,109,64),'Next','#ffe4bc','#855505')
        elif name=='Help_talk':
            for box,title in [((88,0,128,17),'Auto'),((88,20,128,37),'Scene'),((4,44,41,61),'Skip'),((48,44,85,61),'Play')]:
                bg=Image.new('RGBA',(box[2]-box[0],17),(57,28,8,230))
                label(box,title,'#efd9b6')
                im.paste(Image.alpha_composite(bg,im.crop(box)),box)
        elif name=='TutorialWindow_Next':
            label((0,0,44,24),'Next','#f9e7ce','#73381b')
        elif name=='TutorialWindow_Prev':
            label((20,0,65,25),'Back','#f9e7ce','#73381b')
        elif tutorials.index(name)>=5:
            from tutorial import layout,blocks
            i=tutorials.index(name)
            for t,d,_,_ in blocks[i]:
                box=(36 if i==16 and t else 0,t,290,d)
                im.paste((0,0,0,0),box)
                areas.append(box)
            for box,text,heading in layout(i,lambda s:sum(face[c][1] for c in s)):
                label(box,text,'#007586' if heading else '#733118',center=heading)
        else:
            y,title,body=pages[int(name[-2:])]
            box=(0,y,290,208)
            im.paste((0,0,0,0),box)
            areas.append(box)
            label((5,y,285,y+16),title,'#007586')
            for i,line in enumerate(body.split('~')):
                top=y+18+i*16
                label((8,top,282,top+16),line,'#733118',center=False)
        if name=='Title_logo':
            # Use the same blade-shaped plaque as the movie title card.
            box=(25,108,302,122)
            label(box,'Tales of the World  -  Reve Unitia','#f3ffef','#003b32')
            band=im.crop(box)
            im.paste((0,0,0,0),box)
            for y in range(108,122):
                inset=abs(2*y-229)
                for x in range(25+inset,302-inset):
                    shade=int(16*(1-abs(x-164)/140)+10*(y-108)/14)
                    im.putpixel((x,y),(0,62+shade,53+shade,255))
            im.alpha_composite(band,(25,108))
            # The shine uses three sprite pieces. The center is stored sideways.
            # Strip embedded kana from the flare while retaining the round halo.
            for y in range(4,208):
                for x in range(357,378):
                    halo=max(0,min(1,(55-((x-404)**2+(y-104)**2)**0.5)/10))
                    glint=max(0,1-abs(x-366)/10)*.47
                    im.putpixel((x,y),(236,255,255,round(255*max(halo,glint))))
            areas.append((357,4,378,208))
            for x in range(29,114):
                for y in range(222,247):
                    a=max(0,1-abs(y-231)/10)*min(1,(x-29)/26,(114-x)/26)
                    im.putpixel((x,y),(236,255,255,round(120*a)))
            areas.append((29,222,114,247))

            # The company line and all three copyright signs come from the original.
            company=im.crop((294,233,507,249)).resize((168,16),Image.LANCZOS)
            im.paste(company,(339,233))
            areas.append((339,233,507,249))
        for spec in regions.get(name,[]):label(*spec)
        for box,title,bg,fg in solid.get(name,[]):
            label(box,title,fg)
            tile=Image.new('RGBA',(box[2]-box[0],box[3]-box[1]),bg)
            im.paste(Image.alpha_composite(tile,im.crop(box)),box)
        for l,t,r,d in areas:
            assert 0<=l<r<=im.width and 0<=t<d<=im.height,(name,l,t,r,d)
            for y in range(t,d):
                for x in range(l,r):
                    pos=index(x,y+offset)
                    buf[pos:pos+4]=bytes(im.getpixel((x,y)))[::-1]
        yield name+'.jtex',bytes(buf),im
    if not only:
        import credits
        yield from credits.generate()
        import legacy_art
        yield from legacy_art.generate()
if __name__=='__main__':
    import sys
    for name,b,im in generate(sys.argv[1:]):
        print(name,len(b))
        bg=Image.new('RGB',im.size,'#443322')
        bg.paste(im,mask=im.getchannel('A'))
        bg.save('work/source/check-'+name+'.png')







