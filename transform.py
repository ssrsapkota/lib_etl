from pyspark.sql.functions import col, datediff, when
from pyspark.sql import DataFrame

def transform(df: DataFrame) -> DataFrame:
    """
    Cleans dates and calculates overdue_days and late_fee if not present.
    """
    # Calculate overdue_days if missing
    if 'overdue_days' not in df.columns:
        df = df.withColumn(
            'overdue_days',
            when(col('return_date').isNotNull() & col('due_date').isNotNull(),
                 datediff(col('return_date'), col('due_date'))
            ).otherwise(None)
        )
    # Calculate late_fee if missing
    if 'late_fee' not in df.columns:
        df = df.withColumn(
            'late_fee',
            when(col('overdue_days') > 0, col('overdue_days') * 1.0).otherwise(0.0)
        )
    return df

def aggregate(df: DataFrame) -> DataFrame:
    """
    Groups by book_id, counts total_borrows, and sums total_late_fee.
    """
    from pyspark.sql.functions import count, sum as _sum
    summary_df = df.groupBy('book_id').agg(
        count('*').alias('total_borrows'),
        _sum('late_fee').alias('total_late_fee')
    )
    return summary_df
