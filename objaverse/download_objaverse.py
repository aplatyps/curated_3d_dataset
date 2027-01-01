import pandas as pd
import objaverse
import objaverse.xl as oxl



uid_file = open("./objaverse/union_selected_good_notin_bsobjaverse_new.txt", "r") 
_uids = uid_file.read() 
uids = _uids.replace('\n', ' ').split(".") 

df_all = pd.read_json("hf://datasets/Zery/BS-Objaverse/objaverse660k_mvllava7b.json")
print(pd.unique(df_all['level']))
small_scenes = df_all[df_all['level'] == 'small_scenes']



annotations = oxl.get_annotations(download_dir="./objaverse")
#sampled_df = annotations.groupby('source').apply(lambda x: x.sample(1)).reset_index(drop=True)
sampled_df = annotations[annotations['source'] == 'smithsonian']

sampled_df
#json_df = pandas.read_json("bs_objaverse382845.json")
#annotations.query('sha256.str.contains("76")') 
#oxl.download_objects(objects=sampled_df)
