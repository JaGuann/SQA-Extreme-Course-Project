@echo off
set PROGRAM=.\distribution-system.exe
set DATA_DIR=data
set WORK_DIR=weekly1

if exist "%WORK_DIR%\daily1.atf" del "%WORK_DIR%\daily1.atf"
if exist "%WORK_DIR%\daily2.atf" del "%WORK_DIR%\daily2.atf"
if exist "%WORK_DIR%\daily3.atf" del "%WORK_DIR%\daily3.atf"

%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily1.atf" < "%WORK_DIR%\input1.txt"
%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily2.atf" < "%WORK_DIR%\input2.txt"
%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily3.atf" < "%WORK_DIR%\input3.txt"
python ..\..\..\Backend\Main.py "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily1.atf","%WORK_DIR%\daily2.atf","%WORK_DIR%\daily3.atf" "%WORK_DIR%\merged_transactions.txt"

set PROGRAM=.\distribution-system.exe
set DATA_DIR=data
set WORK_DIR=weekly2

if exist "%WORK_DIR%\daily1.atf" del "%WORK_DIR%\daily1.atf"
if exist "%WORK_DIR%\daily2.atf" del "%WORK_DIR%\daily2.atf"
if exist "%WORK_DIR%\daily3.atf" del "%WORK_DIR%\daily3.atf"

%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily1.atf" < "%WORK_DIR%\input1.txt"
%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily2.atf" < "%WORK_DIR%\input2.txt"
%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily3.atf" < "%WORK_DIR%\input3.txt"
python ..\..\..\Backend\Main.py "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily1.atf","%WORK_DIR%\daily2.atf","%WORK_DIR%\daily3.atf" "%WORK_DIR%\merged_transactions.txt"

set PROGRAM=.\distribution-system.exe
set DATA_DIR=data
set WORK_DIR=weekly3

if exist "%WORK_DIR%\daily1.atf" del "%WORK_DIR%\daily1.atf"
if exist "%WORK_DIR%\daily2.atf" del "%WORK_DIR%\daily2.atf"
if exist "%WORK_DIR%\daily3.atf" del "%WORK_DIR%\daily3.atf"

%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily1.atf" < "%WORK_DIR%\input1.txt"
%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily2.atf" < "%WORK_DIR%\input2.txt"
%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily3.atf" < "%WORK_DIR%\input3.txt"
python ..\..\..\Backend\Main.py "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily1.atf","%WORK_DIR%\daily2.atf","%WORK_DIR%\daily3.atf" "%WORK_DIR%\merged_transactions.txt"

set PROGRAM=.\distribution-system.exe
set DATA_DIR=data
set WORK_DIR=weekly4

if exist "%WORK_DIR%\daily1.atf" del "%WORK_DIR%\daily1.atf"
if exist "%WORK_DIR%\daily2.atf" del "%WORK_DIR%\daily2.atf"
if exist "%WORK_DIR%\daily3.atf" del "%WORK_DIR%\daily3.atf"

%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily1.atf" < "%WORK_DIR%\input1.txt"
%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily2.atf" < "%WORK_DIR%\input2.txt"
%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily3.atf" < "%WORK_DIR%\input3.txt"
python ..\..\..\Backend\Main.py "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily1.atf","%WORK_DIR%\daily2.atf","%WORK_DIR%\daily3.atf" "%WORK_DIR%\merged_transactions.txt"

set PROGRAM=.\distribution-system.exe
set DATA_DIR=data
set WORK_DIR=weekly5

if exist "%WORK_DIR%\daily1.atf" del "%WORK_DIR%\daily1.atf"
if exist "%WORK_DIR%\daily2.atf" del "%WORK_DIR%\daily2.atf"
if exist "%WORK_DIR%\daily3.atf" del "%WORK_DIR%\daily3.atf"

%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily1.atf" < "%WORK_DIR%\input1.txt"
%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily2.atf" < "%WORK_DIR%\input2.txt"
%PROGRAM% "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily3.atf" < "%WORK_DIR%\input3.txt"
python ..\..\..\Backend\Main.py "%DATA_DIR%\currentaccounts.txt" "%DATA_DIR%\availablegames.txt" "%DATA_DIR%\gamescollection.txt" "%WORK_DIR%\daily1.atf","%WORK_DIR%\daily2.atf","%WORK_DIR%\daily3.atf" "%WORK_DIR%\merged_transactions.txt"

pause