class Solution {
public:
    int bulbSwitch(int n) {
        vector<int> v(n, 0);

        for(int j = 1; j <= n; j++){
            for(int i = j-1; i < n; i += j){
                v[i] = !v[i];
            }
        }

        int count = 0;

        for(int i : v){
            if(i == 1) count++;
        }

        return count;
    }
};
