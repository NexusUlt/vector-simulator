import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# 1. ページ全体の設定
st.set_page_config(page_title="ベクトル合成シミュレーター", layout="centered")
st.title("ベクトル合成のリアルタイム可視化")
st.markdown("基底ベクトル $v_1$ と $v_2$ の係数を操作し、空間の構造変化を直感的に検証してください。")

# 2. UIコンポーネント（サイドバーにスライダーを配置）
st.sidebar.header("パラメータの操作")
# -5.0から5.0の範囲を0.1刻みで動かす
a = st.sidebar.slider("係数 a", min_value=-5.0, max_value=5.0, value=1.0, step=0.1)
b = st.sidebar.slider("係数 b", min_value=-5.0, max_value=5.0, value=1.0, step=0.1)

# 3. 数理モデルと演算
v1 = np.array([2, 1])
v2 = np.array([-1, 2])
target = a * v1 + b * v2

# 4. 可視化空間の構築（Matplotlib）
fig, ax = plt.subplots(figsize=(8, 8))
limit = 12
ax.set_xlim(-limit, limit)
ax.set_ylim(-limit, limit)
ax.grid(True, linestyle='--', alpha=0.6)
ax.axhline(0, color='black', linewidth=1)
ax.axvline(0, color='black', linewidth=1)
ax.set_aspect('equal')

# ベクトルの描画
ax.quiver(0, 0, a*v1[0], a*v1[1], angles='xy', scale_units='xy', scale=1, 
          color='blue', alpha=0.4, label=f'a * v1 ({a:.1f}倍)')
ax.quiver(a*v1[0], a*v1[1], b*v2[0], b*v2[1], angles='xy', scale_units='xy', scale=1, 
          color='red', alpha=0.4, label=f'b * v2 ({b:.1f}倍)')
ax.quiver(0, 0, target[0], target[1], angles='xy', scale_units='xy', scale=1, 
          color='green', width=0.012, label=f'合成ベクトル: ({target[0]:.1f}, {target[1]:.1f})')

ax.plot(target[0], target[1], 'go', markersize=8)
ax.legend(loc='upper left')

# 5. Streamlit上へのグラフ出力
st.pyplot(fig)