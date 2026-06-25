# -*- coding: utf-8 -*-
"""
Created on Sat Nov  1 18:23:21 2025

"""

import streamlit as st
import sqlite3

baglanti = sqlite3.connect("yemek_tarifleri.db")
cursor = baglanti.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS yemek(
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    icerik TEXT NOT NULL,
    turu TEXT NOT NULL)''')

def yemek_ekle(name,icerik,turu):
    cursor.execute('INSERT INTO yemek(name,icerik,turu) VALUES (?,?,?)',(name,icerik,turu))
    baglanti.commit()

def yemek_ara(arananveri):
    cursor.execute("SELECT * FROM yemek WHERE name like ?",('%' + arananveri+'%',))
    data =cursor.fetchall()
    return data

def yemekler():
    cursor.execute("select * from yemek")
    data = cursor.fetchall()
    return data

st.title("yemek tarifleri uygulaması")
menu = ["yemek tarifi ekle","yemek tarifleri","yemek ara"]
secenek = st.sidebar.selectbox("menü", menu)

if secenek == "yemek tarifi ekle":
    st.subheader("yemek tarifleri ekleme formu")
    
    yemek_adi = st.text_input("yemek adı yazınız")
    yemek_icerik =st.text_area("Yemek tarifi açıklamasını yazınız.")
    yemek_turu = st.text_input("Yemek türünü yazınız.")
    submit = st.button("tarif ekle")
    
    if submit:
        yemek_ekle(yemek_adi, yemek_icerik, yemek_turu)
        st.success("tarif başarıyla kaydedildi")
elif secenek=="yemek ara":
    st.subheader("yemek tarfifi arama formu")
    aranan = st.text_input("Lütfen aramak istediğiniz yemeği yazınız")
    submit = st.button("yemek ara")
    if submit:
        sonuc = yemek_ara(aranan)
        if sonuc:
            for veri in sonuc:
                st.write(f"Yemek adı: {veri[1]}")
                st.write(f"Yemek içeriği : {veri[2]}")
                st.write(f"yemek türü: {veri[3]}")
                st.write("--------------------")         

else:
    st.subheader("yemek tarifleri")
    data = yemekler()
    for veri in data:
        st.text(f"YEMEK ADI: {veri[1]}")
        st.text(f"YEMEK İÇERİĞİ: {veri[2]}")
        st.text(f"YEMEK TÜRÜ: {veri[3]}")
        st.write("-----------")
        
        
        
        
        






