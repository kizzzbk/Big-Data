#!/bin/bash

HDFS_DIR=/nb

# Xóa output cũ
hdfs dfs -rm -r -f $HDFS_DIR/train_out

# Upload data nếu chưa có
hdfs dfs -mkdir -p $HDFS_DIR
hdfs dfs -put -f data.csv $HDFS_DIR/

# Chạy MapReduce training
hadoop jar /opt/hadoop-3.4.2/share/hadoop/tools/lib/hadoop-streaming-3.4.2.jar \
  -input $HDFS_DIR/data.csv \
  -output $HDFS_DIR/train_out \
  -mapper "python3 train_mapper.py" \
  -reducer "python3 train_reducer.py" \
  -file train_mapper.py \
  -file train_reducer.py

# Lấy model về local
hdfs dfs -getmerge $HDFS_DIR/train_out model.txt

echo "✅ Training xong → model.txt"
