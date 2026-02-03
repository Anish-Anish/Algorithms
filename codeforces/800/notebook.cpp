#include <bits/stdc++.h>

using namespace std;

int main(){

    int t;

    cin >> t;

    while(t--){
        int n,k;

        cin >> n>>k;

        string s;
        cin >> s;

        int ans = 0;

        int last_one = -1000000; 

        for (int i = 0; i < n; i++) {
            if (s[i] == '1') {
                if (i - last_one >= k) {
                    ans++;
                    last_one = i;
                }
            }
        }

        cout << ans << "\n";
    }

    return 0;
}