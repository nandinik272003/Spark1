"""
Apache Spark Implementation of NEET Marks Analyzer
This file demonstrates how the NEET marks analyzer would be implemented using Apache Spark
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *

def initialize_spark():
    """Initialize Spark session"""
    spark = SparkSession.builder \
        .appName("NEETMarksAnalyzer") \
        .config("spark.sql.adaptive.enabled", "true") \
        .config("spark.sql.adaptive.coalescePartitions.enabled", "true") \
        .getOrCreate()
    return spark

def create_sample_data(spark):
    """Create sample NEET student data as a Spark DataFrame"""
    # Define schema
    schema = StructType([
        StructField("student_id", IntegerType(), True),
        StructField("name", StringType(), True),
        StructField("physics", IntegerType(), True),
        StructField("chemistry", IntegerType(), True),
        StructField("biology", IntegerType(), True)
    ])
    
    # Sample data
    data = [
        (1, "Aarav Patel", 180, 175, 178),
        (2, "Zara Khan", 170, 180, 172),
        (3, "Arjun Reddy", 175, 170, 180),
        (4, "Priya Sharma", 165, 175, 170),
        (5, "Rohan Gupta", 180, 165, 175),
        (6, "Meera Desai", 172, 178, 174),
        (7, "Kabir Singh", 168, 172, 176),
        (8, "Anaya Iyer", 178, 174, 170),
        (9, "Dev Malhotra", 174, 168, 178),
        (10, "Ishaan Nair", 176, 176, 172),
        (11, "Saanvi Rao", 171, 179, 173),
        (12, "Advik Menon", 177, 171, 175),
        (13, "Diya Pillai", 169, 173, 177),
        (14, "Vihaan Chatterjee", 173, 177, 169),
        (15, "Aanya Bose", 179, 169, 174),
        (16, "Krishna Yadav", 175, 175, 175),
        (17, "Tanvi Joshi", 167, 178, 171),
        (18, "Reyansh Mishra", 179, 172, 173),
        (19, "Ira Shah", 172, 170, 179),
        (20, "Atharv Trivedi", 174, 177, 170)
    ]
    
    # Create DataFrame
    df = spark.createDataFrame(data, schema)
    
    # Calculate total and percentage
    df = df.withColumn("total", col("physics") + col("chemistry") + col("biology")) \
           .withColumn("percentage", round((col("total") / 720) * 100, 2))
    
    return df

def calculate_rankings(df):
    """Calculate rankings based on total marks"""
    # Add rank column
    ranked_df = df.orderBy(desc("total")) \
                  .withColumn("rank", row_number().over(Window.orderBy(desc("total"))))
    return ranked_df

def get_top_students(df, n=10):
    """Get top N students"""
    top_students = df.filter(col("rank") <= n) \
                     .select("rank", "name", "physics", "chemistry", "biology", "total", "percentage") \
                     .orderBy("rank")
    return top_students

def get_subject_toppers(df):
    """Get toppers in each subject"""
    physics_topper = df.orderBy(desc("physics")).limit(1).select("name", "physics")
    chemistry_topper = df.orderBy(desc("chemistry")).limit(1).select("name", "chemistry")
    biology_topper = df.orderBy(desc("biology")).limit(1).select("name", "biology")
    total_topper = df.orderBy(desc("total")).limit(1).select("name", "total")
    
    return {
        "physics": physics_topper,
        "chemistry": chemistry_topper,
        "biology": biology_topper,
        "total": total_topper
    }

def calculate_statistics(df):
    """Calculate statistics for all subjects"""
    stats = df.agg(
        count("*").alias("total_students"),
        avg("physics").alias("avg_physics"),
        avg("chemistry").alias("avg_chemistry"),
        avg("biology").alias("avg_biology"),
        avg("total").alias("avg_total"),
        min("total").alias("min_total"),
        max("total").alias("max_total"),
        stddev("total").alias("stddev_total")
    )
    return stats

def subject_wise_analysis(df):
    """Analyze performance subject-wise"""
    subject_analysis = df.select(
        avg("physics").alias("avg_physics"),
        min("physics").alias("min_physics"),
        max("physics").alias("max_physics"),
        avg("chemistry").alias("avg_chemistry"),
        min("chemistry").alias("min_chemistry"),
        max("chemistry").alias("max_chemistry"),
        avg("biology").alias("avg_biology"),
        min("biology").alias("min_biology"),
        max("biology").alias("max_biology")
    )
    return subject_analysis

def main():
    # Initialize Spark
    spark = initialize_spark()
    
    try:
        # Create sample data
        print("Creating sample NEET student data...")
        student_df = create_sample_data(spark)
        
        # Calculate rankings
        print("Calculating student rankings...")
        ranked_df = calculate_rankings(student_df)
        
        # Show top 10 students
        print("\nTop 10 NEET Aspirants:")
        print("-" * 80)
        top_students_df = get_top_students(ranked_df, 10)
        top_students_df.show(truncate=False)
        
        # Calculate statistics
        print("\nNEET Examination Statistics:")
        print("-" * 50)
        stats_df = calculate_statistics(ranked_df)
        stats_df.show(truncate=False)
        
        # Subject-wise analysis
        print("\nSubject-wise Analysis:")
        print("-" * 50)
        subject_analysis_df = subject_wise_analysis(ranked_df)
        subject_analysis_df.show(truncate=False)
        
        # Get subject toppers
        print("\nSubject Toppers:")
        print("-" * 30)
        toppers = get_subject_toppers(ranked_df)
        
        print("Physics Topper:")
        toppers["physics"].show(truncate=False)
        
        print("Chemistry Topper:")
        toppers["chemistry"].show(truncate=False)
        
        print("Biology Topper:")
        toppers["biology"].show(truncate=False)
        
        print("Overall Topper:")
        toppers["total"].show(truncate=False)
        
        print("\nSpark job completed successfully!")
        
    except Exception as e:
        print(f"Error occurred: {e}")
    finally:
        # Stop Spark session
        spark.stop()

if __name__ == "__main__":
    main()