import streamlit as st
import pandas as pd
import os
import re
import matplotlib.pyplot as plt

st.set_page_config(page_title="Аналіз VHI", layout="wide")
st.title("Аналіз вегетаційних індексів (VCI, TCI, VHI)")

PROVINCES = {
    1: 'Вінницька', 2: 'Волинська', 3: 'Дніпропетровська', 4: 'Донецька', 5: 'Житомирська',
    6: 'Закарпатська', 7: 'Запорізька', 8: 'Івано-Франківська', 9: 'Київська', 10: 'Кіровоградська',
    11: 'Луганська', 12: 'Львівська', 13: 'Миколаївська', 14: 'Одеська', 15: 'Полтавська',
    16: 'Рівненська', 17: 'Сумська', 18: 'Тернопільська', 19: 'Харківська', 20: 'Херсонська',
    21: 'Хмельницька', 22: 'Черкаська', 23: 'Чернівецька', 24: 'Чернігівська', 25: 'Республіка Крим',
    26: 'Київ (місто)', 27: 'Севастополь'
}

@st.cache_data
def load_data(folder_path):
    all_data = []
    if not os.path.exists(folder_path):
        return pd.DataFrame()
    
    for filename in os.listdir(folder_path):
        if filename.endswith('.csv'):
            file_path = os.path.join(folder_path, filename)
            try:
                with open(file_path, 'r') as f:
                    lines = f.readlines()
                
                start_idx = 0
                for i, line in enumerate(lines):
                    if 'vhi' in line.lower() or 'year' in line.lower():
                        start_idx = i + 1
                        break
                
                parsed_data = []
                for line in lines[start_idx:]:
                    clean_line = re.sub(r'<[^>]+>', '', line).strip()
                    if not clean_line:
                        continue
                    
                    parts = [p.strip() for p in clean_line.split(',')]
                    if len(parts) >= 7:
                        parsed_data.append({
                            'year': parts[0],
                            'week': parts[1],
                            'VCI': parts[4],
                            'TCI': parts[5],
                            'VHI': parts[6]
                        })
                
                df = pd.DataFrame(parsed_data)
                for col in ['year', 'week', 'VCI', 'TCI', 'VHI']:
                    df[col] = pd.to_numeric(df[col], errors='coerce')
                
                df = df.dropna()
                
                numbers = re.findall(r'\d+', filename)
                prov_id = int(numbers[0]) if numbers else 1
                
                df['Province_ID'] = prov_id
                df['Province_Name'] = PROVINCES.get(prov_id, f"Область {prov_id}")
                all_data.append(df)
            except Exception as e:
                continue
                
    if not all_data:
        return pd.DataFrame()
        
    final_df = pd.concat(all_data, ignore_index=True)
    return final_df

df = load_data('vhi_data')

if df.empty:
    st.error("Не вдалося прочитати дані. Папка порожня або файли пошкоджені.")
    st.stop()

df = df[df['VHI'] != -1.0]

if df.empty:
    st.error("Після очищення таблиця виявилася порожньою.")
    st.stop()

min_y, max_y = int(df['year'].min()), int(df['year'].max())

if 'idx' not in st.session_state:
    st.session_state.idx = 'VHI'
if 'prov' not in st.session_state:
    st.session_state.prov = 'Київська'
if 'weeks' not in st.session_state:
    st.session_state.weeks = (1, 52)
if 'years' not in st.session_state:
    st.session_state.years = (min_y, max_y)
if 'asc' not in st.session_state:
    st.session_state.asc = False
if 'desc' not in st.session_state:
    st.session_state.desc = False

def reset_filters():
    st.session_state.idx = 'VHI'
    st.session_state.prov = 'Київська'
    st.session_state.weeks = (1, 52)
    st.session_state.years = (min_y, max_y)
    st.session_state.asc = False
    st.session_state.desc = False

col_filters, col_main = st.columns([1, 3])

with col_filters:
    st.header("Фільтри")

    index_type = st.selectbox("Оберіть індекс", ['VCI', 'TCI', 'VHI'], key='idx')
    available_provinces = sorted(df['Province_Name'].unique())
    province = st.selectbox("Оберіть область", available_provinces, key='prov')

    weeks = st.slider("Інтервал тижнів", 1, 52, key='weeks')
    years = st.slider("Інтервал років", min_y, max_y, key='years')

    st.markdown("---")
    st.subheader("Сортування таблиці")
    sort_asc = st.checkbox("За зростанням", key='asc')
    sort_desc = st.checkbox("За спаданням", key='desc')

    st.markdown("---")
    st.button("Скинути фільтри", on_click=reset_filters)

filtered_df = df[
    (df['Province_Name'] == province) &
    (df['year'] >= st.session_state.years[0]) & (df['year'] <= st.session_state.years[1]) &
    (df['week'] >= st.session_state.weeks[0]) & (df['week'] <= st.session_state.weeks[1])
]

if st.session_state.asc and st.session_state.desc:
    with col_filters:
        st.warning("Обрано обидва сортування! Застосовано спадання.")
    filtered_df = filtered_df.sort_values(by=index_type, ascending=False)
elif st.session_state.asc:
    filtered_df = filtered_df.sort_values(by=index_type, ascending=True)
elif st.session_state.desc:
    filtered_df = filtered_df.sort_values(by=index_type, ascending=False)

with col_main:
    tab1, tab2, tab3 = st.tabs(["Таблиця", "Графік динаміки", "Порівняння областей"])

    with tab1:
        st.subheader(f"Дані для області: {province}")
        st.dataframe(filtered_df[['year', 'week', 'VCI', 'TCI', 'VHI']], use_container_width=True)

    with tab2:
        st.subheader(f"Динаміка {index_type} ({st.session_state.years[0]}-{st.session_state.years[1]})")
        if not filtered_df.empty:
            plot_df = filtered_df.sort_values(by=['year', 'week'])
            fig, ax = plt.subplots(figsize=(10, 4))
            time_axis = plot_df['year'].astype(int).astype(str) + "-W" + plot_df['week'].astype(int).astype(str)
            ax.plot(time_axis, plot_df[index_type], color='green', linewidth=1.5)
            ax.set_xlabel("Рік та Тиждень")
            ax.set_ylabel(index_type)
            ax.grid(True, linestyle='--', alpha=0.6)
            plt.xticks(time_axis[::max(1, len(time_axis)//10)], rotation=45) 
            st.pyplot(fig)
        else:
            st.info("Немає даних для побудови графіка.")

    with tab3:
        st.subheader(f"Середнє значення {index_type} по всіх областях")
        comp_df = df[
            (df['year'] >= st.session_state.years[0]) & (df['year'] <= st.session_state.years[1]) &
            (df['week'] >= st.session_state.weeks[0]) & (df['week'] <= st.session_state.weeks[1])
        ]
        if not comp_df.empty:
            mean_idx = comp_df.groupby('Province_Name')[index_type].mean().sort_values(ascending=False)
            fig2, ax2 = plt.subplots(figsize=(12, 6))
            colors = ['red' if prov == province else 'steelblue' for prov in mean_idx.index]
            ax2.bar(mean_idx.index, mean_idx.values, color=colors)
            ax2.set_ylabel(f"Середній {index_type}")
            plt.xticks(rotation=90)
            ax2.grid(axis='y', linestyle='--', alpha=0.6)
            st.pyplot(fig2)
        else:
            st.info("Немає даних для порівняння.")