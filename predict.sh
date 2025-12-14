#!/bin/bash

HDFS_DIR=/nb

# Xóa output cũ
hdfs dfs -rm -r -f $HDFS_DIR/predict_out

# Upload test + model
hdfs dfs -put -f test.csv $HDFS_DIR/
hdfs dfs -put -f model.txt $HDFS_DIR/

# Chạy MapReduce prediction
hadoop jar /opt/hadoop-3.4.2/share/hadoop/tools/lib/hadoop-streaming-3.4.2.jar \
  -input $HDFS_DIR/test.csv \
  -output $HDFS_DIR/predict_out \
  -mapper "python3 predict_mapper.py model.txt" \
  -reducer "python3 predict_reducer.py" \
  -file predict_mapper.py \
  -file predict_reducer.py \
  -file model.txt

# Lấy kết quả về local
hdfs dfs -getmerge $HDFS_DIR/predict_out result.txt

echo "✅ Predict xong → result.txt"
