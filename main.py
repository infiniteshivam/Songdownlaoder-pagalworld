import requests
from bs4 import BeautifulSoup
def search(songname):
    """It searches for the song  

    Args:
        songname (str): exact name of the song

    Returns:
        dict: SongName,image,url for next page
    """
    u=requests.Session()
    main_link=f"https://pagalnew.com"
    i={'Cookie':''}
    x=u.get(main_link)

    cookies=u.cookies
    for cookie in cookies:
        # (cookie.name, cookie.value)
        i['Cookie'] = f'{cookie.name}={cookie.value}'
    
    mlink=f"https://pagalnew.com/search.php?find={songname}"
    h=u.get(mlink,headers=i)
    # print(h.status_code)
    mtext=h.text
    soup = BeautifulSoup(mtext,"html.parser")
   
    all_a_tags = soup.find_all('a')

    # Extract href attributes from <a> tags
    href_attributes = [tag.get('href') for tag in all_a_tags]

    # Find all <div class="main_page_category_music_txt"> tags
    all_div_tags = soup.find_all('div', class_='main_page_category_music_txt')

    # Extract data within <div class="main_page_category_music_txt"> tags
    div_tag_data = [tag.text.strip() for tag in all_div_tags]

    # Find all <img> tags
    all_img_tags = soup.find_all('img')

    # Extract src attributes from <img> tags
    src_attributes = [tag.get('src') for tag in all_img_tags]

    href = len(href_attributes)
    div = len(div_tag_data)
    img = len(src_attributes)
    thref = href-div
    timg = img-div
    href = href_attributes[thref:]
    title = div_tag_data
    img = src_attributes[timg:]

    m_dict = {}
    for i,name in enumerate(title):
        img_ = img[i]
        y = img_.replace('..','') if img_.startswith('..') else img_
        m_dict[name] = {'href':f'https://pagalnew.com{href[i]}','img':f'https://pagalnew.com{y}'}
        
    return m_dict
def ap(hrf):
    """url for the final downloading of the song

    Args:
        href (str): final path for the song downloading

    Returns:
        str: 2nd page link
    """
    mlink=hrf
    h=requests.get(mlink)
    h_data=h.content
    sp = BeautifulSoup(h_data,"html.parser")
    
    n=(sp.find(class_="col-lg-6 col-md-6 col-sm-12 col-xs-12 main_page_category_music"))
    
    anchor_tag = n.find('a')

    # Extract the href attribute value
    href_value = anchor_tag['href']

    return href_value

def final(href):
    """all the final details 

    Args:
        href (str): final path for song downloading

    Returns:
        str: all the necessary details 
    """
    mlink= ap(href)
    h=requests.get(mlink)
    h_data=h.content
    sp = BeautifulSoup(h_data,"html.parser")
    # doc1= sp.prettify()
    # print(doc1)
    # n=(sp.find(class_="downloaddiv"))
    all_b_tags = sp.find_all('b')

    ## Initialize variables to store extracted information
    song_name = None
    album = None
    singer = None
    starcast = None
    composer = None

    # Iterate through all <b> tags to find the required information
    for tag in all_b_tags:
        if tag.text.strip() == "Song Name:":
            song_name = tag.find_next_sibling(string=True).strip()
        elif tag.text.strip() == "Album:":
            if album:
                album += ", " + tag.find_next_sibling(string=True).strip()
            else:
                album = tag.find_next_sibling(string=True).strip()
        elif tag.text.strip() == "Singer(s):":
            singer = tag.find_next_sibling(string=True).strip()
        elif tag.text.strip() == "Starcast:":
            starcast = tag.find_next_sibling(string=True).strip()
        elif tag.text.strip() == "Composer:":
            composer = tag.find_next_sibling(string=True).strip()


    a_tags = sp.find_all('a', class_='dbutton')
    
    href_values = []
    for a in a_tags:
        ah = a['href']
        href_values.append(f'https://pagalnew.com{ah}' if ah.startswith('/') else ah)

    # Print the extracted information
    # print("Song Name:", song_name)
    # print("Album:", album)
    # print("Singer(s):", singer)
    # print("Starcast:", starcast)
    # print("Composer:", composer)
    # print(href_values)

    j={}
    j['Song']=song_name
    j['album']=album
    j['singer']=singer
    j['cast']=starcast
    j['composer']=composer
    j['URLS']=href_values

    return j


user=input("song name please! ")   
v=search(user)
l=[]
for i,x in enumerate (v,start=1):
    print(i,x)
    l.append(x)
inp= int(input("choose the number of song you wnat to download "))     
sname=l[inp-1]
data=v[sname]
hrf=data['href']
print(hrf)
final = final(hrf)
print(final)