from pyspark.sql import SparkSession
spark = SparkSession.builder.getOrCreate()
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType, DateType, TimestampType     
sc=spark.sparkContext
#-----------------------------------------
#Define path & Schema For DataFarme 
path = "/home/youssef/sql-data-warehouse-project/01_datasets/source_crm/cust_info.csv"


bronze_schema =StructType([
    StructField("cst_id", IntegerType(),True),
    StructField("cst_firstname", StringType(),True),
    StructField("cst_lastname", StringType(),True),
    StructField("cst_age", IntegerType(),True),
    StructField("cst_gndr", StringType(),True),
    StructField("cst_create_date", DateType(),True),
    StructField("cst_marital_status", StringType(),True)
])

#--------------------------------------------
#Create DataFrame From CSV File Using Defined Schema

bronze_df =(
    spark.read
    .csv(path, header=True, schema=bronze_schema)
)

#--------------------------------------------
#basic information about the DataFrame(Validation of the DataFrame)


print (f"Bronze DataFrame Schema: {bronze_df.schema} , Number of Rows: {bronze_df.count()}")

#---------------------------------------
#Write the Bronze Layer As Parquet 

bronze_df.write.mode("overwrite").parquet("/home/youssef/sql-data-warehouse-project/02_datalake/bronze/cust_info")


