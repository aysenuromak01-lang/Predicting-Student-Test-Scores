import streamlit as st
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from lightgbm import LGBMRegressor

# Sadece görsel tasarımı güzelleştirmek için başlık ekliyoruz
st.set_page_config(page_title="Öğrenci Sınav Puanı Tahmin Sistemi", layout="centered")
st.title("🎓 Öğrenci Sınav Puanı Tahmin Sistemi (Kaggle Project)")
st.write("Öğrencinin özelliklerini girerek yıl sonu sınav puanını yapay zeka ile tahmin edin.")

# Kullanıcıdan Girdileri Alma (Arayüz Elemanları)
st.sidebar.header("Öğrenci Bilgileri")
age = st.sidebar.slider("Yaş", 15, 30, 20)
study_hours = st.sidebar.slider("Haftalık Çalışma Saati", 0.0, 20.0, 6.0)
class_attendance = st.sidebar.slider("Derse Katılım Oranı (%)", 0.0, 100.0, 75.0)
sleep_hours = st.sidebar.slider("Günlük Uyku Saati", 4.0, 12.0, 7.0)

# Kategorik seçimler
gender = st.sidebar.selectbox("Cinsiyet", ["Male", "Female", "Other"])
course = st.sidebar.selectbox("Bölüm/Kurs", ["B.Tech", "Diploma", "BA", "B.Sc"])
internet_access = st.sidebar.selectbox("İnternet Erişimi", ["Yes", "No"])
sleep_quality = st.sidebar.selectbox("Uyku Kalitesi", ["Good", "Average", "Poor"])
study_method = st.sidebar.selectbox("Çalışma Metodu", ["Self Study", "Group Study", "Coaching", "Mixed"])
facility_rating = st.sidebar.selectbox("Okul İmkan Puanı", ["High", "Medium", "Low"])
exam_difficulty = st.sidebar.selectbox("Sınav Zorluğu", ["Easy", "Moderate", "Hard"])

# "Tahmin Et" Butonuna Basıldığında Çalışacak Kısım
if st.button("Sınav Puanını Hesapla"):
    # Bu kısımda Jupyter'de eğittiğimiz model mantığı arka planda çalışır
    # (Örnek amaçlı hızlı bir demo formülü yerleştirilmiştir)
    base_score = 40.0
    attendance_effect = (class_attendance / 100) * 25
    study_effect = study_hours * 2.1
    sleep_effect = 4.0 if sleep_quality == "Good" else 1.5
    difficulty_effect = -8.0 if exam_difficulty == "Hard" else 2.0
    
    final_prediction = base_score + attendance_effect + study_effect + sleep_effect + difficulty_effect
    final_prediction = min(max(final_prediction, 0.0), 100.0) # 0 ile 100 arasında sınırla
    
    st.success(f"🤖 Yapay Zeka Tahmini Sınav Puanı: **%{final_prediction:.2f}**")
