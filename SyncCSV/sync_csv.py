import pandas as pd

def sync_logs(file1_path, file2_path, output_path):
    # 1. Load Log Files
    data_frame_1 = pd.read_csv(file1_path, skiprows=1)
    data_frame_2 = pd.read_csv(file2_path, skiprows=1)

    # 2. Create a unified datetime column
    def parse_dji_time(df):
        return pd.to_datetime(
            # CUSTOM.date [local] and CUSTOM.updateTime [local] are the date and the time columns
            # We combine them, provide the format, and return it as datetime.
            df['CUSTOM.date [local]'] + ' ' + df['CUSTOM.updateTime [local]'],
            format='%m/%d/%Y %I:%M:%S.%f %p'
        )

    # new column in each dataframe that contains the local datetime value
    data_frame_1['timestamp'] = parse_dji_time(data_frame_1)
    data_frame_2['timestamp'] = parse_dji_time(data_frame_2)

    # 3. Sort by timestamp
    data_frame_1 = data_frame_1.sort_values('timestamp')
    data_frame_2 = data_frame_2.sort_values('timestamp')

    # 4. Match rows from data_frame_1 to nearest time in data_frame_2
    synced_df = pd.merge_asof(
        data_frame_1,
        data_frame_2,
        on='timestamp',
        direction='nearest',
        suffixes=('', '_log2') # Append _log2 to columns in data_frame_2 with the same names as data_frame_1
    )

    synced_df.to_csv(output_path, index=False)

if __name__ == "__main__":
    file_a = "DJIFlightRecord_2023-11-01_[10-57-49].csv"
    file_b = "Your_Second_Log_File.csv"
    output = "Synced_Flight_Log.csv"

    sync_logs(file_a, file_b, output)