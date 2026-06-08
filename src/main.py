from bs4 import BeautifulSoup
import requests
import streamlit as st

url='https://www.technolife.com/product/list/69_800_801/%D8%AA%D9%85%D8%A7%D9%85%DB%8C-%DA%AF%D9%88%D8%B4%DB%8C%E2%80%8C%D9%87%D8%A7'
response=requests.get(url)
if response.status_code==200:
    soup=BeautifulSoup(response.text,'html.parser')

if 'page' not in st.session_state:
    st.session_state['page']='main'

st.title('MINI STORE',text_alignment='center')

if st.session_state['page']=='main':
    c1,c2,c3=st.columns(3)
    if c1.button("PHONES",width=200):
        st.session_state['page']='phone'
        st.rerun()




if st.session_state['page']=='phone':
    st.title('PHONES',text_alignment='center')
    if st.sidebar.button('back'):
        st.session_state['page']='main'
        st.rerun()
    base_url='https://www.technolife.com/'
    describe=soup.select('section.relative.w-full h2')
    price=soup.select('section.relative.w-full div.flex.justify-between p.text-primary-shade-1')
    price2=soup.select('section.relative.w-full div.flex.justify-end ')
    image=soup.select('div.relative.mx-auto a img')

    

    for i in price2:
        try:
            float(i.get_text())
        
        except:
            if i.get_text()!='':
                price.insert(price2.index(i),i)
    

    while len(price)!=0:
        c=st.columns(4)
        for i in range(4):
            
            with c[i]:
                fl=base_url+image[0].get('src')
                r=requests.get(fl)
                st.image(r.content,width='content')

                st.text(describe[0].get_text())
                st.text(price[0].get_text())
                describe.remove(describe[0])
                price.remove(price[0])
                image.remove(image[0])


