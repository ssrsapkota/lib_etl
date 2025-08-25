from pyspark.sql import DataFrame

def extract(spark, csv_path) -> DataFrame:
    """
    Reads library_transactions.csv into a Spark DataFrame.
    Schema: transaction_id, book_id, user_id, issue_date, return_date, due_date, overdue_days, late_fee
    """
    df = spark.read.option('header', True).option('inferSchema', True).csv(csv_path)
    return df
