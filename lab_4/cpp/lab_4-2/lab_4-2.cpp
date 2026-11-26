#include <string>
#include <iostream>
using namespace std;


int main() {
    string str;
    cout << "Введите слово/предложение: " << "\n";
    getline(cin, str);


    int countWords = 0;
    bool inWord = false;   // флаг: внутри слова или нет


    for (int i = 0; i < str.length(); i++) {
        if (str[i] != ' ') {
            if (!inWord) {
                countWords++;

                inWord = true;
            }
        }
        else {
            inWord = false;
        }
    }

    cout << "Count words: " << countWords << "\n";

    return 0;
}




