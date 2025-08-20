import pandas as pd
import os

path = "./collected_datas/소비자_트렌드_및_검색_데이터"

xlsxs = [os.path.join(path, xlsx) for xlsx in os.listdir(path) if xlsx.endswith('.xlsx')]

for i in range(len(xlsxs)):
    path = xlsxs[i]

    df = pd.read_excel(path)

    df2 = df.iloc[5:].copy()
    df2.columns = df2.iloc[0]
    df2 = df2.iloc[1:].reset_index(drop=True)

    df2.to_csv(path.replace('.xlsx', '.csv'))