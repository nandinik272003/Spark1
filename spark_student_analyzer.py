"""

Apache Spark Implementation of Student Marks Analyzer
This file demonstrates how the student marks analyzer would be implemented using Apache Spark
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *

def initialize_spark():
    """Initialize Spark session"""
    spark = SparkSession.builder \
        .appName("StudentMarksAnalyzer") \
        .config("spark.sql.adaptive.enabled", "true") \
        .config("spark.sql.adaptive.coalescePartitions.enabled", "true") \
        .getOrCreate()
    return spark

def create_sample_data(spark):
    """Create sample student data as a Spark DataFrame"""
    # Define schema
    schema = StructType([
        StructField("student_id", IntegerType(), True),
        StructField("name", StringType(), True),
        StructField("subject", StringType(), True),
        StructField("mark", IntegerType(), True)
    ])
    
    # Sample data
    data = [
        (1, "Alice Johnson", "Mathematics", 85),
        (1, "Alice Johnson", "Physics", 92),
        (1, "Alice Johnson", "Chemistry", 78),
        (1, "Alice Johnson", "Biology", 96),
        (1, "Alice Johnson", "English", 88),
        (2, "Bob Smith", "Mathematics", 75),
        (2, "Bob Smith", "Physics", 82),
        (2, "Bob Smith", "Chemistry", 68),
        (2, "Bob Smith", "Biology", 79),
        (2, "Bob Smith", "English", 74),
        (3, "Charlie Brown", "Mathematics", 95),
        (3, "Charlie Brown", "Physics", 98),
        (3, "Charlie Brown", "Chemistry", 92),
        (3, "Charlie Brown", "Biology", 94),
        (3, "Charlie Brown", "English", 97),
        (4, "Diana Prince", "Mathematics", 68),
        (4, "Diana Prince", "Physics", 72),
        (4, "Diana Prince", "Chemistry", 65),
        (4, "Diana Prince", "Biology", 71),
        (4, "Diana Prince", "English", 69),
        (5, "Edward Davis", "Mathematics", 88),
        (5, "Edward Davis", "Physics", 85),
        (5, "Edward Davis", "Chemistry", 91),
        (5, "Edward Davis", "Biology", 87),
        (5, "Edward Davis", "English", 90)
    ]
    
    # Create DataFrame
    df = spark.createDataFrame(data, schema)
    return df

def calculate_student_averages(df):
    """Calculate average marks for each student"""
    student_avg = df.groupBy("student_id", "name") \
        .agg(
            avg("mark").alias("average"),
            count("mark").alias("subjects_count"),
            min("mark").alias("min_mark"),
            max("mark").alias("max_mark")
        ) \
        .withColumn("grade", 
            when(col("average") >= 90, "A")
            .when(col("average") >= 80, "B")
            .when(col("average") >= 70, "C")
            .when(col("average") >= 60, "D")
            .otherwise("F")
        )
    return student_avg

def calculate_class_statistics(df):
    """Calculate overall class statistics"""
    class_stats = df.agg(
        avg("mark").alias("class_average"),
        min("mark").alias("class_min"),
        max("mark").alias("class_max"),
        stddev("mark").alias("class_stddev")
    )
    return class_stats

def get_top_performers(student_avg_df, n=5):
    """Get top N performing students"""
    top_performers = student_avg_df.orderBy(desc("average")).limit(n)
    return top_performers

def get_grade_distribution(student_avg_df):
    """Get distribution of grades"""
    grade_dist = student_avg_df.groupBy("grade") \
        .agg(count("*").alias("count")) \
        .orderBy("grade")
    return grade_dist

def subject_wise_analysis(df):
    """Analyze performance subject-wise"""
    subject_analysis = df.groupBy("subject") \
        .agg(
            avg("mark").alias("avg_mark"),
            min("mark").alias("min_mark"),
            max("mark").alias("max_mark"),
            stddev("mark").alias("std_dev"),
            count("mark").alias("student_count")
        ) \
        .orderBy(desc("avg_mark"))
    return subject_analysis

def main():
    # Initialize Spark
    spark = initialize_spark()
    
    try:
        # Create sample data
        print("Creating sample student data...")
        student_df = create_sample_data(spark)
        student_df.show()
        
        # Calculate student averages
        print("\nCalculating student averages...")
        student_avg_df = calculate_student_averages(student_df)
        student_avg_df.show()
        
        # Calculate class statistics
        print("\nCalculating class statistics...")
        class_stats_df = calculate_class_statistics(student_df)
        class_stats_df.show()
        
        # Get top performers
        print("\nTop 3 performers:")
        top_performers_df = get_top_performers(student_avg_df, 3)
        top_performers_df.show()
        
        # Grade distribution
        print("\nGrade distribution:")
        grade_dist_df = get_grade_distribution(student_avg_df)
        grade_dist_df.show()
        
        # Subject-wise analysis
        print("\nSubject-wise analysis:")
        subject_analysis_df = subject_wise_analysis(student_df)
        subject_analysis_df.show()
        
        # Save results to Parquet files (optional)
        # student_avg_df.write.mode("overwrite").parquet("output/student_averages")
        # class_stats_df.write.mode("overwrite").parquet("output/class_stats")
        
        print("\nSpark job completed successfully!")
        
    except Exception as e:
        print(f"Error occurred: {e}")
    finally:
        # Stop Spark session
        spark.stop()

if __name__ == "__main__":
    main()