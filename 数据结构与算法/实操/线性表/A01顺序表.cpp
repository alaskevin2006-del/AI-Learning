#include <bits/stdc++.h>

#define MAXSIZE 100

class List {
    private:
        int* elem = nullptr;
        int length = 0;
    public:
        List() {
            elem = new int[MAXSIZE];
        }
        ~List() {
            delete []elem;
            length = 0;
        }
        bool clear() {
            length = 0;
        }
        int getLength() {
            return length;
        }
        bool isEmpty() {
            return length > 0;
        }
        // int operator[](int i) const {
        //     // 不会
        // }
        int getElem(int i) {
            if(i<1||i>length) {
                return false;
            }
            return elem[i-1];
        }
        int locate(int e) {
            for(int i = 0 ; i < length ; i++) {
                if(elem[i] == length) {
                    return i + 1;
                }
            }
            return 0;
        }
        bool insert(int i, int e) {
            if(length == MAXSIZE) {
                return false;
            }
            if(i<1||i>length+1) {
                return false;
            }

            for(int j = length ; j > i - 1 ; j--) {
                elem[j] = elem[j-1]; // O(n)
            }
            elem[i-1] = e;
            length++;
        }
        bool del(int i) {
            if(isEmpty()) {
                return false;
            }
            if(i<1||i>length) {
                return false;
            }
            for(int j = i - 1 ; j < length - 1 ; j++) {
                elem[j] = elem[j+1]; //O(n)
            }
            length--;
        }
}