import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 设置中文字体显示
plt.rcParams['font.sans-serif'] = ['SimHei'] # 指定默认字体，解决中文显示问题
plt.rcParams['axes.unicode_minus'] = False # 解决保存图像是负号'-'显示为方块的问题

# 任务 1：数据清洗
print("--- 任务 1：数据清洗 ---")
# 1. 读取 csv 数据
try:
    df = pd.read_csv('超市销售数据.csv')
    print("数据前五行：")
    print(df.head())
    print("\n每一列数据类型：")
    print(df.dtypes)
except FileNotFoundError:
    print("未找到'超市销售数据.csv'文件，请确保文件在同级目录下。")
    exit()

# 2. 空值处理
# 利润列空值填充为 0
df['利润'] = df['利润'].fillna(0)
# 其余字段存在空值，直接删除对应整行数据
df = df.dropna()

# 3. 格式转换
# 将【订单日期】转为标准日期格式
df['订单日期'] = pd.to_datetime(df['订单日期'])
# 新增字段【订单月份】，格式示例：2025-01
df['订单月份'] = df['订单日期'].dt.strftime('%Y-%m')

# 4. 异常值剔除
# 销售额、购买数量≤0的异常订单，直接删除该行
df = df[(df['销售额'] > 0) & (df['数量'] > 0)]

print("\n清洗后数据信息：")
print(df.info())

# 任务 2：数据计算与统计分析
print("\n--- 任务 2：数据计算与统计分析 ---")
# 1. 统计全年总销售额、总利润、整体利润率
total_sales = df['销售额'].sum()
total_profit = df['利润'].sum()
profit_margin = total_profit / total_sales if total_sales != 0 else 0
print(f"全年总销售额: {total_sales:.2f}")
print(f"全年总利润: {total_profit:.2f}")
print(f"整体利润率: {profit_margin:.2%}")

# 2. 按产品类别分组，统计每一类产品总销售额、总利润
category_group = df.groupby('产品类别')[['销售额', '利润']].sum().reset_index()
print("\n按产品类别统计：")
print(category_group)

# 3. 筛选出订单销售额排名前 5 的客户名单
# 按照客户进行分组统计销售额，并排序取前5
top_5_customers = df.groupby(['客户 ID', '客户姓名'])['销售额'].sum().reset_index()
top_5_customers = top_5_customers.sort_values(by='销售额', ascending=False).head(5)
print("\n销售额排名前5的客户名单：")
print(top_5_customers)

# 4. 按月份分组，统计 2025 年每个月总销售额
df_2025 = df[df['订单日期'].dt.year == 2025]
monthly_sales = df_2025.groupby('订单月份')['销售额'].sum().reset_index()
print("\n2025年每个月总销售额：")
print(monthly_sales)

# 任务 3：可视化绘图
print("\n--- 任务 3：可视化绘图 ---")

# 1. 利润分布直方图
plt.figure(figsize=(10, 6))
sns.histplot(df['利润'], bins=50, kde=True)
plt.title('利润分布直方图')
plt.xlabel('利润')
plt.ylabel('频数')
plt.tight_layout()
plt.savefig('1_利润分布直方图.png')
plt.close()

# 2. 产品类别并列双柱图
# 使用melt将宽表转长表以适应seaborn的barplot
category_group_melted = category_group.melt(id_vars='产品类别', value_vars=['销售额', '利润'], var_name='指标', value_name='金额')
plt.figure(figsize=(10, 6))
sns.barplot(data=category_group_melted, x='产品类别', y='金额', hue='指标')
plt.title('三大产品类别销售额与利润对比')
plt.xlabel('产品类别')
plt.ylabel('金额')
plt.legend(title='指标')
plt.tight_layout()
plt.savefig('2_产品类别并列双柱图.png')
plt.close()

# 3. 子类销售额饼图
sub_category_sales = df.groupby('产品子类别')['销售额'].sum().sort_values(ascending=False)
top_8 = sub_category_sales.head(8)
others = pd.Series({'其他': sub_category_sales.iloc[8:].sum()})
pie_data = pd.concat([top_8, others])

plt.figure(figsize=(10, 8))
plt.pie(pie_data, labels=pie_data.index, autopct='%1.1f%%', startangle=140)
plt.title('产品子类别销售额占比 (TOP8及其他)')
plt.tight_layout()
plt.savefig('3_子类销售额饼图.png')
plt.close()

# 4. 月度销售额折线图
plt.figure(figsize=(12, 6))
sns.lineplot(data=monthly_sales, x='订单月份', y='销售额', marker='o')
plt.title('2025年全年月度销售额涨跌趋势')
plt.xlabel('订单月份')
plt.ylabel('销售额')
plt.xticks(rotation=45)
plt.grid(True, linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('4_月度销售额折线图.png')
plt.close()

# 5. 指标相关性热力图
corr_cols = ['销售额', '利润', '数量', '折扣']
corr_matrix = df[corr_cols].corr()

plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', vmin=-1, vmax=1, center=0)
plt.title('销售核心指标相关性热力图')
plt.tight_layout()
plt.savefig('5_指标相关性热力图.png')
plt.close()

print("5张可视化图片已成功生成并在当前目录下保存。")

# 任务 4：数据分析结论（代码中仅保留占位输出）
print("\n--- 任务 4：数据分析结论 ---")
print("参考图表即可进行简答（如需文字报告请查阅相关输出文档）。")
