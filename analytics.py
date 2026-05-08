def analyze_dataframe(df):
    analysis = {
        "rows": len(df),
        "columns": len(df.columns),
        "missing_values": int(df.isnull().sum().sum()),
        "summary": df.describe(include='all').to_dict()
    }

    return analysis