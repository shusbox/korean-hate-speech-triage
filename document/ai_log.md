| 시각 | 요청 요약 | 내 예상 | 결과 | 내가 확인·수정한 것 |
|---|---|---|---|---|
| 2026-12-07 09:20 | UnSmile train/valid EDA(행 수, 자료형·결측치, 라벨별 1 비율, clean==0 악플 비율), notebooks/01_eda.ipynb 저장 | 일반 댓글보다 악플이 다수일 것이다. | train 15,005행 / valid 3,737행, 결측치 0, 악플(clean==0) 비율 train 75.1% · valid 75.0%. | 일반 댓글과 달리 악플이 75%이고 정상이 25%이다. |
| 2026-12-08 09:43 | Train/Valid/Test 분할, notebooks/02_split.ipynb 저장. 공식 valid → test.csv, 공식 train → 8:2 층화 분할(clean 기준, random_state=42, pandas만 사용) | Train, Valid, Test로 나누어질 것이다. | Train 12,005행(악플 75.08%) / Valid 3,000행(악플 75.10%) / Test 3,737행. 중복 문장 1쌍("이시국에 먼말이더냐", 라벨 다름)을 Train에 모음 | 데이터 분할이 정상적으로 완료되었다. |
| 2026-12-08 | 결측치·이상치 처리, notebooks/03_missing_outliers.ipynb 저장. Valid/Test 행은 지우지 않고 Train의 라벨 모순 행만 제거 | 결측지와 이상치가 처리될 것이다. | 결측치 0, 길이 3~155자(원본이 약 150자에서 잘려 있음, 튀는 값 없음), 한글 없는 문장 Train 17·Valid 7(유지), 혐오 종류 없는 악플 각 1건(유지). 라벨이 반대인 중복 문장 2행 제거 → data/train_clean.csv 12,003행(악플 75.08%) | 같은 문장인데 정답이 반대로 되어있는 문젱을 제거한 것을 확인하였다. |
