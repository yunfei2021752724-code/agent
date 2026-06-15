from langchain_core.tools import tool
from typing import Optional
import pandas as pd
from pathlib import Path


# ============================================================
# 一、数据查询与获取类
# ============================================================

@tool
def query_element_data(element: Optional[str] = None, region: Optional[str] = None) -> str:
    """查询指定区域某元素的地球化学数据（含量、背景值等）。"""
    csv_path=Path(__file__).parent / "geochem_data.csv"
    excel_path=Path(__file__).parent / "geochem_data.xlsx"
    col_name = f"{element}_ppm"

    if csv_path.is_file():
        df = pd.read_csv(csv_path)
    elif excel_path.is_file():
        df = pd.read_excel(excel_path)
    else:
        return f"未找到数据文件"

    df_region=df[df["region"].str.contains(region)]
    values=df_region[col_name]
    sample_count=len(values)
    means_val=values.mean()
    std_val=values.std()
    result=(
    f"【{region} - {element} 地球化学数据】\n"
    f"- 样品数：{sample_count}\n"
    f"- 平均值：{means_val:.1f} ppm\n"
    f"- 标准差：{std_val:.1f}\n"
    f"- 最小值：{values.min():.1f} ppm\n"
    f"- 最大值：{values.max():.1f} ppm\n"
    )
    return result

@tool
def get_sample_info(sample_id: Optional[str] = None) -> str:
    """根据样品编号获取采样位置、岩性、分析结果等元数据。"""
    return f"已查询样品 {sample_id or '未知'} 的元数据"

@tool
def list_elements_in_dataset(dataset: Optional[str] = None) -> str:
    """列出数据集中包含的所有分析元素。"""
    return f"已列出 {dataset or '指定数据集'} 中的所有分析元素"


# ============================================================
# 二、统计计算类
# ============================================================

@tool
def calc_statistics(element: Optional[str] = None, region: Optional[str] = None) -> str:
    """计算某元素在指定区域的平均值、标准差、变异系数、峰度、偏度等统计量。"""
    return f"已计算 {element or '元素'} 在 {region or '指定区域'} 的统计量"

@tool
def calc_anomaly_threshold(element: Optional[str] = None, method: Optional[str] = None) -> str:
    """计算元素异常下限。method可为mean+2std(均值+2倍标准差)、累积频率法、趋势面法等。"""
    return f"已计算 {element or '元素'} 的异常下限（方法：{method or 'mean+2std'}）"

@tool
def calc_element_ratio(numerator: Optional[str] = None, denominator: Optional[str] = None) -> str:
    """计算元素比值，如 Cu/Zn、Th/U 等指示性比值。"""
    return f"已计算比值：{numerator or '分子元素'} / {denominator or '分母元素'}"

@tool
def correlation_matrix(elements: Optional[list] = None) -> str:
    """计算多元素间的相关系数矩阵，用于识别元素共生组合。"""
    element_list = elements or []
    return f"已计算 {len(element_list)} 个元素的相关系数矩阵"

@tool
def cluster_analysis(elements: Optional[list] = None, method: Optional[str] = None) -> str:
    """对元素进行聚类分析（R型聚类），识别元素组合关系。method可为R型或Q型。"""
    element_list = elements or []
    return f"已对 {len(element_list)} 个元素进行 {method or 'R型'} 聚类分析"


# ============================================================
# 三、异常识别类
# ============================================================

@tool
def identify_anomalies(element: Optional[str] = None, threshold: Optional[float] = None) -> str:
    """识别超出异常下限的异常点位及异常强度。threshold为异常下限值。"""
    return f"已识别 {element or '指定元素'} 的异常点位（异常下限：{threshold or '自动计算'}）"

@tool
def calc_contrast_value(element: Optional[str] = None, sample_id: Optional[str] = None) -> str:
    """计算某样品某元素的衬度值（元素含量 / 背景值），反映异常富集程度。"""
    return f"已计算样品 {sample_id or '未知'} 中 {element or '元素'} 的衬度值"

@tool
def calc_nap_value(elements: Optional[list] = None) -> str:
    """计算规格化面金属量（NAP），评估异常规模。NAP = 面积 x 平均衬度。"""
    element_list = elements or []
    return f"已计算 {len(element_list)} 个元素的 NAP 值"


# ============================================================
# 四、解释推断类
# ============================================================

@tool
def interpret_anomaly(elements: Optional[list] = None, geological_setting: Optional[str] = None) -> str:
    """根据元素组合和地质背景，推断异常类型（矿致异常/岩性异常/表生富集等）。"""
    element_list = elements or []
    return f"已对 {element_list} 在 {geological_setting or '指定地质背景'} 下进行异常解释"

@tool
def suggest_exploration_target(elements: Optional[list] = None) -> str:
    """根据元素异常组合，建议可能的矿床类型和下一步勘查方向。"""
    element_list = elements or []
    return f"已根据 {element_list} 异常组合建议勘查方向"


# ============================================================
# 五、空间分析与成图类
# ============================================================

@tool
def spatial_interpolation(element: Optional[str] = None, region: Optional[str] = None, method: Optional[str] = None) -> str:
    """空间插值，生成元素地球化学等值线图或栅格表面。method可为kriging（克里金）、idw（反距离加权）、spline（样条）等。"""
    return f"已使用 {method or 'kriging'} 方法对 {element or '元素'} 在 {region or '指定区域'} 进行空间插值"

@tool
def geochemical_zonation(elements: Optional[list] = None, section_direction: Optional[str] = None) -> str:
    """元素分带序列分析，计算元素轴向/横向/纵向分带指数，判断矿体剥蚀程度。"""
    element_list = elements or []
    return f"已对 {len(element_list)} 个元素进行 {section_direction or '轴向'} 分带序列分析"

@tool
def spatial_autocorrelation(element: Optional[str] = None, region: Optional[str] = None) -> str:
    """空间自相关分析（Moran's I、Geary's C），判断元素空间分布模式（聚集/离散/随机）。"""
    return f"已计算 {element or '元素'} 在 {region or '指定区域'} 的空间自相关指数"

@tool
def trend_surface_analysis(element: Optional[str] = None, region: Optional[str] = None, order: Optional[int] = None) -> str:
    """趋势面分析，分离元素的区域趋势与局部异常分量。order为多项式阶数（1-6）。"""
    return f"已对 {element or '元素'} 在 {region or '指定区域'} 进行 {order or 3} 阶趋势面分析"


# ============================================================
# 六、多变量高级统计类
# ============================================================

@tool
def factor_analysis(elements: Optional[list] = None, n_factors: Optional[int] = None, rotation: Optional[str] = None) -> str:
    """因子分析/主成分分析（PCA），提取元素组合主因子，揭示元素共生关系。rotation可为varimax（方差最大旋转）、promax（斜交旋转）等。"""
    element_list = elements or []
    return f"已对 {len(element_list)} 个元素进行因子分析（因子数：{n_factors or '自动'}，旋转：{rotation or 'varimax'}）"

@tool
def discriminant_analysis(elements: Optional[list] = None, groups: Optional[list] = None) -> str:
    """判别分析，根据元素含量区分不同地质体、矿化类型或蚀变带。"""
    element_list = elements or []
    group_list = groups or []
    return f"已对 {len(element_list)} 个元素在 {len(group_list)} 个分组间进行判别分析"

@tool
def regression_analysis(dependent: Optional[str] = None, independents: Optional[list] = None, method: Optional[str] = None) -> str:
    """回归分析（一元/多元线性回归），建立元素间或元素与环境变量间的定量关系。method可为linear、stepwise、ridge等。"""
    indep_list = independents or []
    return f"已建立 {dependent or '因变量'} 与 {len(indep_list)} 个自变量的 {method or 'linear'} 回归模型"

@tool
def compositional_data_transform(elements: Optional[list] = None, method: Optional[str] = None) -> str:
    """成分数据转换，解决地球化学数据的闭合效应（定和问题）。method可为clr（中心对数比）、ilr（等距对数比）、alr（加性对数比）。"""
    element_list = elements or []
    return f"已对 {len(element_list)} 个元素进行 {method or 'clr'} 成分数据转换"


# ============================================================
# 七、地球化学指标与分类类
# ============================================================

@tool
def calc_alteration_index(index_type: Optional[str] = None, elements: Optional[list] = None) -> str:
    """计算岩石蚀变指数。index_type可为CIA（化学蚀变指数）、AI（蚀变指数）、CCPI（绿泥石-碳酸盐-黄铁矿指数）、A-CN-K等。"""
    element_list = elements or []
    return f"已计算 {len(element_list)} 个元素的 {index_type or 'CIA'} 蚀变指数"

@tool
def calc_weathering_index(index_type: Optional[str] = None, elements: Optional[list] = None) -> str:
    """计算风化指数。index_type可为CIW（化学风化指数）、WIP（风化潜力指数）、PIA（斜长石蚀变指数）、WIS等。"""
    element_list = elements or []
    return f"已计算 {len(element_list)} 个元素的 {index_type or 'CIW'} 风化指数"

@tool
def lithogeochemical_classification(elements: Optional[list] = None, classification_scheme: Optional[str] = None) -> str:
    """岩石地球化学分类判别。classification_scheme可为TAS（全碱-硅图）、AFM、R1-R2、Pearce微量元素判别图等。"""
    element_list = elements or []
    return f"已使用 {classification_scheme or 'TAS'} 方案对 {len(element_list)} 个元素组成进行岩石分类"

@tool
def map_deposit_type(elements: Optional[list] = None) -> str:
    """根据元素异常组合和比值特征，匹配已知矿床模型（斑岩型、矽卡岩型、VMS、SEDEX、造山型金矿等）。"""
    element_list = elements or []
    return f"已根据 {element_list} 元素组合匹配矿床类型"


# ============================================================
# 八、数据预处理类
# ============================================================

@tool
def data_cleaning(elements: Optional[list] = None, dataset: Optional[str] = None, method: Optional[str] = None) -> str:
    """数据清洗：缺失值填补（均值/中位数/KNN）、离群值处理（IQR/MAD）、低于检出限处理（替换为1/2检出限）。"""
    element_list = elements or []
    return f"已对 {dataset or '指定数据集'} 中 {len(element_list)} 个元素进行 {method or '缺失值填补'} 数据清洗"

@tool
def data_normalization(elements: Optional[list] = None, dataset: Optional[str] = None, method: Optional[str] = None) -> str:
    """数据标准化/归一化。method可为zscore（Z分数）、minmax（极差标准化）、robust（稳健标准化）、log（对数变换）等。"""
    element_list = elements or []
    return f"已对 {dataset or '指定数据集'} 中 {len(element_list)} 个元素进行 {method or 'zscore'} 标准化"

@tool
def batch_query(sample_ids: Optional[list] = None, elements: Optional[list] = None, dataset: Optional[str] = None) -> str:
    """批量查询多个样品的多个元素数据，返回结构化数据表。"""
    sample_list = sample_ids or []
    element_list = elements or []
    return f"已从 {dataset or '指定数据集'} 批量查询 {len(sample_list)} 个样品的 {len(element_list)} 个元素数据"


# ============================================================
# 九、报告与可视化类
# ============================================================

@tool
def generate_anomaly_report(elements: Optional[list] = None, region: Optional[str] = None) -> str:
    """生成单元素或综合异常查证报告，包含异常特征、地质解释和勘查建议。"""
    element_list = elements or []
    return f"已生成 {len(element_list)} 个元素在 {region or '指定区域'} 的异常查证报告"

@tool
def plot_diagram(diagram_type: Optional[str] = None, elements: Optional[list] = None, region: Optional[str] = None) -> str:
    """生成地质常用图件。diagram_type可为boxplot（箱线图）、ternary（三元图）、scatter（散点图）、dendrogram（聚类树状图）、scree（碎石图）、qqplot（Q-Q图）等。"""
    element_list = elements or []
    return f"已生成 {diagram_type or 'boxplot'} 图件（{len(element_list)} 个元素，{region or '指定区域'}）"

@tool
def export_results(elements: Optional[list] = None, region: Optional[str] = None, format: Optional[str] = None) -> str:
    """导出分析结果为文件。format可为excel（Excel）、csv、shapefile（SHP）、geojson、pdf等。"""
    element_list = elements or []
    return f"已将 {len(element_list)} 个元素在 {region or '指定区域'} 的分析结果导出为 {format or 'excel'} 格式"
