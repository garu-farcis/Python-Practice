"""Dataset: sensor_log.npy  (1200 × 8)
Columns: 0=temp_c, 1=humidity, 2=pressure, 3=wind_speed,
         4=voltage, 5=current, 6=vibration, 7=noise_db

1. Using slicing, extract rows 100:700 and columns [0, 3, 5, 7].
   On this sub-array, use broadcasting to subtract the column-wise median
   from every element. Then compute the sum of absolute values for each row
   (aggregation) and return the index of the row with the largest sum."""