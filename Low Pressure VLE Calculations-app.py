import streamlit as st

# --- 页面设置 ---
st.set_page_config(page_title="Ch6-3-3: 闪蒸与共沸", layout="centered")

# --- 侧边栏：老师模式 ---
st.sidebar.title("🔧 调试设置")
unlock_all = st.sidebar.checkbox("我是老师 (一键解锁所有关卡)", value=False)

# --- 初始化状态 ---
if 'level_flash' not in st.session_state:
    st.session_state.level_flash = 1 
if 'q_status_flash' not in st.session_state:
    st.session_state.q_status_flash = {} 

# --- 核心函数 ---
def create_question(q_id, q_text, options, correct_idx, recall_title, recall_content):
    st.markdown(f"#### Q{q_id}: {q_text}")
    key = f"q_{q_id}_flash"
    user_choice = st.radio("请选择：", options, key=key, index=None)
    submit = st.button(f"提交 Q{q_id}", key=f"btn_{q_id}_flash")
    
    is_correct = False
    if submit and user_choice:
        if options.index(user_choice) == correct_idx:
            st.success("✅ 正确！")
            st.session_state.q_status_flash[q_id] = True
            is_correct = True
        else:
            st.error("❌ 错误")
            st.session_state.q_status_flash[q_id] = False
            with st.expander(f"💡 {recall_title} (点我补课)", expanded=True):
                st.info(recall_content)
    elif st.session_state.q_status_flash.get(q_id, False):
        st.success("✅ 已通过")
        is_correct = True
    st.markdown("---")
    return is_correct

# --- 标题区 ---
st.title("💥 第六章 第3节(3)：低压下汽液平衡的计算")
st.write("当系统处于两相区时，进料会分裂成气液两相，这叫**闪蒸**。")
st.info("🎯 **任务**：掌握等温闪蒸的计算逻辑 (Rachford-Rice) 和共沸点的特征。")

# ==========================================
# 关卡 1：闪蒸基础 (Flash Basics) - 4题
# ==========================================
st.header("第一关：闪蒸的物理图景 ⚗️")
st.caption("这一关有4道题，建立闪蒸的物料和相平衡概念。")

# Q1: 闪蒸发生的条件
q1_ok = create_question(
    q_id=1,
    q_text="对于给定组成 $z_i$ 的进料，要发生气液分离（闪蒸），系统的压力 P 必须满足：",
    options=[
        "P > P_bubble (泡点压力)",
        "P < P_dew (露点压力)",
        "P_dew < P < P_bubble",
        "P = P_critical"
    ],
    correct_idx=2,
    recall_title="两相区",
    recall_content="**夹在中间**\n\n"
                   "- 如果 $P > P_{bubble}$，全是液体（未沸腾）。\n"
                   "- 如果 $P < P_{dew}$，全是气体（过热）。\n"
                   "- 只有在泡点和露点之间，系统才会分裂成气液两相。"
)

# Q2: 物料守恒方程
q2_ok = create_question(
    q_id=2,
    q_text="设进料摩尔分数为 $z_i$，气化分率 (Vapor Fraction) 为 $\\psi = V/F$。组分 i 的物料衡算方程是：",
    options=[
        "z_i = y_i + x_i",
        "z_i = ψ * y_i + (1 - ψ) * x_i",
        "z_i = x_i / y_i",
        "z_i = ψ * x_i + (1 - ψ) * y_i"
    ],
    correct_idx=1,
    recall_title="杠杆规则",
    recall_content="**Mass Balance**\n\n"
                   "总物料：$F = V + L$\n"
                   "组分物料：$F z_i = V y_i + L x_i$\n"
                   "两边除以 F，引入 $\\psi = V/F$：\n"
                   "$z_i = \\psi y_i + (1-\\psi)x_i$。"
)

# Q3: 相平衡常数 K
q3_ok = create_question(
    q_id=3,
    q_text="引入相平衡常数 $K_i = y_i / x_i$。在修正 Raoult 定律适用的低压下，$K_i$ 等于：",
    options=[
        "P_i_sat / P",
        "γ_i * P_i_sat / P",
        "P / P_i_sat",
        "1"
    ],
    correct_idx=1,
    recall_title="K 的定义",
    recall_content="**Modified Raoult's Law**\n\n"
                   "由 $y_i P = x_i \\gamma_i P_i^{sat}$，\n"
                   "得 $K_i = y_i / x_i = \\frac{\\gamma_i P_i^{sat}}{P}$。\n"
                   "K 值反映了组分跑去气相的能力。"
)

# Q4: 自由度分析
q4_ok = create_question(
    q_id=4,
    q_text="对于一个二元体系的**等温闪蒸**计算（已知进料组成 z，温度 T，压力 P），我们主要求解哪三个变量？",
    options=[
        "x_1, y_1, V/F",
        "T, P, V",
        "γ_1, γ_2, P",
        "z_1, z_2, F"
    ],
    correct_idx=0,
    recall_title="输出是什么",
    recall_content="**Output**\n\n"
                   "输入：$z_i, T, P$。\n"
                   "输出：液相组成 $x_i$，气相组成 $y_i$，以及气化了多少 $\\psi = V/F$。"
    )

# --- 判定 1 ---
if (q1_ok and q2_ok and q3_ok and q4_ok) or unlock_all:
    if st.session_state.level_flash < 2:
        st.session_state.level_flash = 2
    st.success("🎉 第一关通关！物料守恒 + 相平衡 = 闪蒸。")
else:
    st.warning("🔒 下一关已锁定。")

# ==========================================
# 关卡 2：Rachford-Rice 方程 (Calculation)
# ==========================================
if st.session_state.level_flash >= 2 or unlock_all:
    st.header("第二关：核心算法 (Rachford-Rice) 📐")
    st.caption("把物料平衡和相平衡结合，消去 x 和 y，只求 V/F。")

    # Q5: 目标函数
    q5_ok = create_question(
        q_id=5,
        q_text="闪蒸计算的核心方程 Rachford-Rice 是基于哪个条件推导出来的？",
        options=[
            "Σ z_i = 1",
            "Σ y_i - Σ x_i = 0",
            "P = Σ P_i",
            "T^V = T^L"
        ],
        correct_idx=1,
        recall_title="归一化条件",
        recall_content="**Sum(y) = Sum(x) = 1**\n\n"
                   "我们利用 $\\sum y_i = 1$ 和 $\\sum x_i = 1$。\n"
                   "两者相减：$\\sum (y_i - x_i) = 0$。\n"
                   "将 $x_i, y_i$ 都用 $z_i, K_i, \\psi$ 表示，代入上式，就得到了只含未知数 $\\psi$ 的方程。"
    )

    # Q6: 方程形式
    q6_ok = create_question(
        q_id=6,
        q_text="Rachford-Rice 方程的通用形式是 $\\sum \\frac{z_i (K_i - 1)}{1 + \\psi (K_i - 1)} = 0$。这个方程关于 $\\psi$ 是：",
        options=[
            "单调递减的 (Monotonically Decreasing)",
            "抛物线形的",
            "正弦波形的",
            "随机的"
        ],
        correct_idx=0,
        recall_title="数值稳定性",
        recall_content="**易于求解**\n\n"
                   "R-R 方程是一个非常漂亮的单调递减函数。\n"
                   "这意味着用牛顿法 (Newton-Raphson) 求解 V/F 非常快且稳定，几乎总能收敛。"
    )

    if (q5_ok and q6_ok) or unlock_all:
        if st.session_state.level_flash < 3:
            st.session_state.level_flash = 3
        st.success("🎉 第二关通关！记住 Rachford-Rice，它是过程模拟软件的心脏。")
    else:
        st.warning("🔒 最终关已锁定。")

# ==========================================
# 关卡 3：共沸点 (Azeotrope)
# ==========================================
if st.session_state.level_flash >= 3 or unlock_all:
    st.header("第三关：分离的极限 - 共沸 🛑")
    st.caption("当 $y = x$ 时，蒸馏就失效了。")

    # Q7: 相对挥发度
    q7_ok = create_question(
        q_id=7,
        q_text="在共沸点处，相对挥发度 $\\alpha_{12} = (y_1/x_1) / (y_2/x_2)$ 等于：",
        options=[
            "0",
            "1",
            "无穷大",
            "P1_sat / P2_sat"
        ],
        correct_idx=1,
        recall_title="挥发能力相同",
        recall_content="**Alpha = 1**\n\n"
                   "因为共沸点 $y_1 = x_1, y_2 = x_2$。\n"
                   "所以 $\\alpha_{12} = 1 / 1 = 1$。\n"
                   "这意味着通过普通蒸馏无法再分离这两个组分。"
    )

    # Q8: 最低共沸点
    q8_ok = create_question(
        q_id=8,
        q_text="对于**正偏差**极大（$\\gamma > 1$）的体系（如乙醇-水），通常会形成____共沸物。",
        options=[
            "最低沸点 (Minimum Boiling)",
            "最高沸点 (Maximum Boiling)",
            "不形成",
            "临界"
        ],
        correct_idx=0,
        recall_title="互相嫌弃",
        recall_content="**Positive Deviation -> Min Boiling**\n\n"
                   "正偏差意味着分子间相互排斥，总压 $P$ 比理想溶液高。\n"
                   "压力高意味着更容易沸腾，所以沸点 $T$ 比纯组分都要低。\n"
                   "所以乙醇-水形成了最低共沸物（78.15°C < 78.3°C, 100°C）。"
    )

    if (q7_ok and q8_ok) or unlock_all:
        st.success("🏆 全通关！\n\n"
                   "总结：\n"
                   "1. **闪蒸**：已知 z, T, P，通过 Rachford-Rice 求 V/F, x, y。\n"
                   "2. **判据**：$P_{dew} < P < P_{bubble}$。\n"
                   "3. **共沸**：$\\alpha=1$，普通精馏的终点，需要变压精馏或萃取精馏来突破。")
