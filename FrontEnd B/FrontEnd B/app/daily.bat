set PROGRAM=".\distribution-system"
set DATA_DIR=""
set WORK_DIR="daily"

del "%WORK_DIR%\daily1.atf"
del "%WORK_DIR%\daily2.atf"
del "%WORK_DIR%\daily3.atf"

%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily1.atf" < "%WORK_DIR%\input1.txt"
%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily2.atf" < "%WORK_DIR%\input2.txt"
%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily3.atf" < "%WORK_DIR%\input3.txt"
python ../../../Backend/Main.py

pause