curl -X GET \
     "https://datasets-server.huggingface.co/rows?dataset=Zery%2FBS-Objaverse&config=BS-Objaverse&split=train&offset=0&length=100"

# List the split names for this dataset
curl -X GET \
     "https://datasets-server.huggingface.co/splits?dataset=Zery%2FBS-Objaverse"

# List the Parquet files for this dataset
curl -X GET \
     "https://huggingface.co/api/datasets/Zery/BS-Objaverse/parquet/BS-Objaverse/train"

curl -X GET https://huggingface.co/datasets/Zery/BS-Objaverse/viewer/BS-Objaverse/train?f[level][value]=%27single_object%27&sort[column]=score&sort[direction]=desc

?f%5Bscore%5D%5Bmin%5D=3&f%5Bscore%5D%5Bmax%5D=6&sort%5Bcolumn%5D=score&sort%5Bdirection%5D=desc

https://huggingface.co/datasets/Zery/BS-Objaverse/viewer/BS-Objaverse/train?f%5Bscore%5D%5Bmin%5D=3&f%5Bscore%5D%5Bmax%5D=4&sort%5Bcolumn%5D=score&sort%5Bdirection%5D=desc