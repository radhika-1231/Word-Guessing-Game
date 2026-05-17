* I do not own the file 'Dictionary_for_Project.txt"; I downloaded it from https://inventwithpython.com/dictionary.txt

* All the code written in Code.py is self-written and not copied from anywhere.

1) To play the game, download both the files Code.py and Dictionary_for_Project.txt and save them in the same folder.
2) Before running the Python file Code.py, you'll have to install pymysql if you want to view the saved attempt history (otherwise, you can remove lines 6-58 in Code.py)
3) If you face any errors even after installing pymysql, you run the following commands one by one:
   i) brew install mysql (or "HOMEBREW_NO_AUTO_UPDATE=1 brew install mysql")
   ii) brew services start mysql
   iii) mysql -u root
   
   To view the saved attempt history after playing the game:
   i) mysql -u root
   ii) SHOW DATABASES;
   iii) USE WORDLE;
   iv) SHOW TABLES;
   v) SELECT * FROM ATTEMPT_HISTORY;
