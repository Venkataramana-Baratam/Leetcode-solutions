class Solution {
public:
    int calculateScore(string word, string chars, vector<int>& limits) {


        unordered_map<int,int> mpp;

        for(char ch: word) {
            mpp[ch]++;
        }
        int cnt = 0;
        for(int i = 0; i < chars.length();i++){

            if(mpp.find(chars[i]) != mpp.end()){
                cnt+=min(mpp[chars[i]],limits[i]);
            }
        }

        return cnt;
    }
};