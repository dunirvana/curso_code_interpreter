
import pandas as pd
import json

class DataAnalytics:

    def __init__(self, data: pd.DataFrame):
        self.data = data

    def get_top_channel_by_viewers(self, top_n=10):
        result = self.data.groupby('Channel')['Watch time(Minutes)'].sum().nlargest(top_n)
        return result

    def get_streamer_stats(self, streamer: str):
        if streamer:
            data = self.data[self.data['Channel'] == streamer]
        else:
            print("Nome do streamer inválido")
            return None

        stats = {
            "average_viewers": int(data['Average viewers'].mean()) if not data.empty else 0,
            "total_watch_time": int(data['Watch time(Minutes)'].sum()) if not data.empty else 0,
            "stream_time": int(data['Stream time(minutes)'].sum()) if not data.empty else 0
        }

        stats_json = json.dumps(stats, indent=4, ensure_ascii=False)
        return stats_json

    def get_top_channel_by_stream_time(self, top_n=10):
        result = self.data.groupby('Channel')['Stream time(minutes)'].sum().nlargest(top_n)
        return result
