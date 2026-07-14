import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# 日本語フォント設定（Windows標準のMeiryoを使用）
plt.rcParams['font.family'] = 'Meiryo'
plt.rcParams['axes.unicode_minus'] = False

# CSV読み込み
df = pd.read_csv('課題3.csv', encoding='utf-8')

# ============================
# 1. 円グラフ：所属ごとの参加者数
# ============================
counts = df['所属'].value_counts()

fig1, ax1 = plt.subplots(figsize=(7, 7))
ax1.pie(
    counts,
    labels=counts.index,
    autopct='%1.1f%%',
    startangle=90,
    counterclock=False,
    textprops={'fontsize': 11}
)
ax1.set_title('所属ごとの参加者数の割合', fontsize=14)
ax1.axis('equal')
fig1.tight_layout()
fig1.savefig('課題3_円グラフ_所属割合.png', dpi=150)

# ============================
# 2. 棒グラフ：所属ごとの平均スコア
# ============================
avg_scores = df.groupby('所属')['スコア'].mean().sort_values(ascending=False)

fig2, ax2 = plt.subplots(figsize=(8, 6))
bars = ax2.bar(avg_scores.index, avg_scores.values, color='steelblue', label='平均スコア')
ax2.set_title('所属ごとの平均スコア', fontsize=14)
ax2.set_xlabel('所属', fontsize=12)
ax2.set_ylabel('平均スコア', fontsize=12)
ax2.set_ylim(0, 100)
ax2.legend()

# 棒の上に数値を表示
for bar in bars:
    height = bar.get_height()
    ax2.annotate(f'{height:.1f}',
                 xy=(bar.get_x() + bar.get_width() / 2, height),
                 xytext=(0, 3),
                 textcoords='offset points',
                 ha='center', fontsize=10)

fig2.tight_layout()
fig2.savefig('課題3_棒グラフ_所属別平均スコア.png', dpi=150)

# ============================
# 3. ヒストグラム：全参加者のスコア分布
# ============================
fig3, ax3 = plt.subplots(figsize=(8, 6))
ax3.hist(df['スコア'], bins=10, range=(60, 100), color='mediumseagreen', edgecolor='black')
ax3.set_title('全参加者のスコア分布', fontsize=14)
ax3.set_xlabel('スコア', fontsize=12)
ax3.set_ylabel('人数', fontsize=12)
fig3.tight_layout()
fig3.savefig('課題3_ヒストグラム_スコア分布.png', dpi=150)

plt.show()

print('グラフを保存しました:')
print(' - 課題3_円グラフ_所属割合.png')
print(' - 課題3_棒グラフ_所属別平均スコア.png')
print(' - 課題3_ヒストグラム_スコア分布.png')
