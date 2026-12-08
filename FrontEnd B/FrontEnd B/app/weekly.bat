set PROGRAM=".\distribution-system"
set DATA_DIR="."
set WORK_DIR="weekly1"

del "%WORK_DIR%\daily1.atf"
del "%WORK_DIR%\daily2.atf"

%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily1.atf" < "%WORK_DIR%\input1.txt"
%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily2.atf" < "%WORK_DIR%\input2.txt"
../../../Backend/Main.py

set PROGRAM=".\distribution-system"
set DATA_DIR="."
set WORK_DIR="weekly2"

del "%WORK_DIR%\daily1.atf"
del "%WORK_DIR%\daily2.atf"

%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily1.atf" < "%WORK_DIR%\input1.txt"
%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily2.atf" < "%WORK_DIR%\input2.txt"
../../../Backend/Main.py

set PROGRAM=".\distribution-system"
set DATA_DIR="."
set WORK_DIR="weekly3"

del "%WORK_DIR%\daily1.atf"
del "%WORK_DIR%\daily2.atf"

%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily1.atf" < "%WORK_DIR%\input1.txt"
%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily2.atf" < "%WORK_DIR%\input2.txt"
@REM  ../../../Backend/Main.py

set PROGRAM=".\distribution-system"
set DATA_DIR="."
set WORK_DIR="weekly4"

del "%WORK_DIR%\daily1.atf"
del "%WORK_DIR%\daily2.atf"

%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily1.atf" < "%WORK_DIR%\input1.txt"
%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily2.atf" < "%WORK_DIR%\input2.txt"
@REM  ../../../Backend/Main.py

set PROGRAM=".\distribution-system"
set DATA_DIR="."
set WORK_DIR="weekly5"

del "%WORK_DIR%\daily1.atf"
del "%WORK_DIR%\daily2.atf"

%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily1.atf" < "%WORK_DIR%\input1.txt"
%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily2.atf" < "%WORK_DIR%\input2.txt"
@REM  ../../../Backend/Main.py

pause

set PROGRAM=.\distribution-system
set DATA_DIR=data
set WORK_DIR=weekly1

del "%WORK_DIR%\daily1.atf"
del "%WORK_DIR%\daily2.atf"
del "%WORK_DIR%\daily3.atf"

%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily1.atf" < "%WORK_DIR%\input1.txt"
%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily2.atf" < "%WORK_DIR%\input2.txt"
%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily3.atf" < "%WORK_DIR%\input3.txt"
(echo %DATA_DIR%\currentaccounts.txt & echo %DATA_DIR%\availablegames.txt & echo %DATA_DIR%\gamescollection.txt & echo .\daily\daily1.atf,.\daily\daily2.atf,.\daily\daily3.atf & echo daily\merged_tranactions.txt) | python ../../../Backend/Main.py

pause