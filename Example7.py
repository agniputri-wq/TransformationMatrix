import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

############################################################
#                        LANGUAGE PACK
############################################################

LANG = {
    "Indonesia": {
        "home": "Beranda",
        "calculator": "Kalkulator",
        "about": "Tentang",
        "title": "Aplikasi Transformasi Matriks",
        "intro": "Aplikasi ini menyediakan Translation, Scaling, Rotation, Shearing, dan Reflection.",
        "input_points": "Masukkan titik (format: x1,y1 ; x2,y2)",
        "choose_op": "Pilih Jenis Transformasi",
        "translation": "Translation",
        "scaling": "Scaling",
        "rotation": "Rotation",
        "shearing": "Shearing",
        "reflection": "Reflection",
        "tx": "Nilai Translasi Tx",
        "ty": "Nilai Translasi Ty",
        "sx": "Faktor Scaling Sx",
        "sy": "Faktor Scaling Sy",
        "angle": "Sudut Rotasi (°)",
        "shx": "Shearing Shx",
        "shy": "Shearing Shy",
        "axis": "Pilih sumbu refleksi",
        "apply": "Terapkan Transformasi",
        "result": "Hasil Transformasi",
        "about_title": "Tentang Aplikasi Web",
        "about_desc": """
Aplikasi ini dikembangkan sebagai alat bantu pembelajaran Transformasi Matriks 
untuk mahasiswa teknik, informatika, dan matematika.  
Aplikasi menyediakan visualisasi transformasi secara langsung sehingga 
pengguna dapat memahami konsep transformasi linear secara intuitif.
        """,
        "features": "Fitur Utama",
        "feat1": "• Translation, Scaling, Rotation, Shearing, Reflection",
        "feat2": "• Input titik manual",
        "feat3": "• Visualisasi transformasi secara instan",
        "feat4": "• Mode terang dan gelap",
        "feat5": "• Mendukung tiga bahasa",
        "team": "Profil Tim",
    },

    "English": {
        "home": "Home",
        "calculator": "Calculator",
        "about": "About",
        "title": "Matrix Transformation Application",
        "intro": "This application provides Translation, Scaling, Rotation, Shearing, and Reflection.",
        "input_points": "Enter points (format: x1,y1 ; x2,y2)",
        "choose_op": "Choose Transformation Type",
        "translation": "Translation",
        "scaling": "Scaling",
        "rotation": "Rotation",
        "shearing": "Shearing",
        "reflection": "Reflection",
        "tx": "Translation Tx",
        "ty": "Translation Ty",
        "sx": "Scaling Sx",
        "sy": "Scaling Sy",
        "angle": "Rotation Angle (°)",
        "shx": "Shearing Shx",
        "shy": "Shearing Shy",
        "axis": "Choose Reflection Axis",
        "apply": "Apply Transformation",
        "result": "Transformation Result",
        "about_title": "About This Web Application",
        "about_desc": """
This web application is designed to help students visualize matrix transformations 
in an intuitive and interactive way. Users can observe how transformations 
affect geometric objects in real-time.
        """,
        "features": "Main Features",
        "feat1": "• Translation, Scaling, Rotation, Shearing, Reflection",
        "feat2": "• Manual point input",
        "feat3": "• Instant transformation visualization",
        "feat4": "• Light and Dark Modes",
        "feat5": "• Supports three languages",
        "team": "Team Profiles",
    },

    "Chinese": {
        "home": "主页",
        "calculator": "计算器",
        "about": "关于我们",
        "title": "矩阵变换应用程序",
        "intro": "本应用提供平移、缩放、旋转、剪切和反射功能。",
        "input_points": "输入点位（格式: x1,y1 ; x2,y2）",
        "choose_op": "选择变换类型",
        "translation": "平移",
        "scaling": "缩放",
        "rotation": "旋转",
        "shearing": "剪切",
        "reflection": "反射",
        "tx": "平移 Tx",
        "ty": "平移 Ty",
        "sx": "缩放 Sx",
        "sy": "缩放 Sy",
        "angle": "旋转角度 (°)",
        "shx": "剪切 Shx",
        "shy": "剪切 Shy",
        "axis": "选择反射轴",
        "apply": "执行变换",
        "result": "变换结果",
        "about_title": "关于此网页应用",
        "about_desc": """
此应用旨在帮助学生以可视化方式理解矩阵变换。  
用户可以实时观察变换如何影响几何对象。
        """,
        "features": "主要功能",
        "feat1": "• 平移、缩放、旋转、剪切、反射",
        "feat2": "• 手动输入点位",
        "feat3": "• 即时变换可视化",
        "feat4": "• 明亮模式和黑暗模式",
        "feat5": "• 支持三种语言",
        "team": "团队成员",
    }
}

############################################################
#               SIDEBAR SETTINGS
############################################################

st.sidebar.title("Team Profiles")
st.sidebar.write("**Agni Aisyah Putri** — SID 004202400137")
st.sidebar.write("**Andita Nurul Azizah** — SID 004202400059")
st.sidebar.write("**Cahyani Dwi Gemawang** — SID 004202400044")

language = st.sidebar.selectbox("Language / Bahasa / 语言", ["Indonesia", "English", "Chinese"])
L = LANG[language]

mode = st.sidebar.radio("Theme Mode", ["Light", "Dark"])

if mode == "Dark":
    plt.style.use("dark_background")
else:
    plt.style.use("default")

page = st.sidebar.radio("Page", [L["home"], L["calculator"], L["about"]])

############################################################
#                      HOME PAGE
############################################################

if page == L["home"]:
    st.title(L["title"])
    st.write(L["intro"])

############################################################
#                      CALCULATOR PAGE
############################################################

if page == L["calculator"]:

    st.title(L["title"])
    st.write(L["intro"])

    # input points
    points_str = st.text_input(L["input_points"], "0,0 ; 1,0 ; 0,1")

    def parse_points(s):
        pts = []
        for p in s.split(";"):
            x, y = p.strip().split(",")
            pts.append([float(x), float(y)])
        return np.array(pts)

    points = parse_points(points_str)

    # type
    operation = st.selectbox(
        L["choose_op"],
        [L["translation"], L["scaling"], L["rotation"], L["shearing"], L["reflection"]]
    )

    def translation_matrix(tx, ty):
        return np.array([[1,0,tx],[0,1,ty],[0,0,1]])

    def scaling_matrix(sx, sy):
        return np.array([[sx,0,0],[0,sy,0],[0,0,1]])

    def rotation_matrix(angle):
        rad = np.radians(angle)
        return np.array([[np.cos(rad), -np.sin(rad),0],
                         [np.sin(rad),  np.cos(rad),0],
                         [0,0,1]])

    def shearing_matrix(shx, shy):
        return np.array([[1,shx,0],[shy,1,0],[0,0,1]])

    def reflection_matrix(axis):
        if axis == "x":
            return np.array([[1,0,0],[0,-1,0],[0,0,1]])
        elif axis == "y":
            return np.array([[-1,0,0],[0,1,0],[0,0,1]])
        else:
            return np.array([[-1,0,0],[0,-1,0],[0,0,1]])

    # parameters
    if operation == L["translation"]:
        tx = st.number_input(L["tx"], 0.0)
        ty = st.number_input(L["ty"], 0.0)
        M = translation_matrix(tx, ty)

    elif operation == L["scaling"]:
        sx = st.number_input(L["sx"], 1.0)
        sy = st.number_input(L["sy"], 1.0)
        M = scaling_matrix(sx, sy)

    elif operation == L["rotation"]:
        angle = st.number_input(L["angle"], 0.0)
        M = rotation_matrix(angle)

    elif operation == L["shearing"]:
        shx = st.number_input(L["shx"], 0.0)
        shy = st.number_input(L["shy"], 0.0)
        M = shearing_matrix(shx, shy)

    elif operation == L["reflection"]:
        axis = st.selectbox(L["axis"], ["x","y","origin"])
        M = reflection_matrix(axis)

    # apply
    if st.button(L["apply"]):
        ones = np.ones((points.shape[0], 1))
        pts_h = np.hstack([points, ones])
        transformed = (M @ pts_h.T).T[:, :2]

        st.subheader(L["result"])
        st.write(M)
        st.write("Original:", points)
        st.write("Transformed:", transformed)

        fig, ax = plt.subplots(figsize=(6,6))
        ax.plot(points[:,0], points[:,1], "bo-", label="Original")
        ax.plot(transformed[:,0], transformed[:,1], "ro-", label="Transformed")
        ax.legend()
        ax.grid(True)
        st.pyplot(fig)

############################################################
#                      ABOUT PAGE
############################################################

if page == L["about"]:
    st.title(L["about_title"])
    st.write(L["about_desc"])
    st.markdown("### " + L["features"])
    st.write(L["feat1"])
    st.write(L["feat2"])
    st.write(L["feat3"])
    st.write(L["feat4"])
    st.write(L["feat5"])

    st.markdown("### " + L["team"])
    st.write("• Agni Aisyah Putri — SID 004202400137")
    st.write("• Andita Nurul Azizah — SID 004202400059")
    st.write("• Cahyani Dwi Gemawang — SID 004202400044")
