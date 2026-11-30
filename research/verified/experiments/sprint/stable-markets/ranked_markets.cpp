// Enumerate normalized rank tables. Each factor maps a worker to a position.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using Row = std::array<int, 8>;
struct Step {
    Row next;
    bool mixed;
    std::vector<int> unions;
};
struct State { int mask, count; };
struct Search {
    int n, limit, full;
    std::array<std::array<std::vector<Step>, 2>, 8> steps;
    std::array<Row, 8> table{}, best{};
    Row used{};
    long long leaves = 0, ties = 0;
    int maximum = 0;
    Search(int size, int defects): n(size), limit(defects), full((1<<n)-1) {
        Row p{};
        std::iota(p.begin(), p.begin()+n, 0);
        do {
            bool deranged=true, mixed=false;
            for(int x=0;x<n;x++) {
                if(p[x]==x) deranged=false;
                if(p[p[x]]!=x) mixed=true;
            }
            if(!deranged || (mixed && !limit)) continue;
            Step step{p,mixed,{}};
            for(int mask=0;mask<=full;mask++){
                int image=0;
                for(int x=0;x<n;x++) if(mask & (1<<x)) image |= 1<<p[x];
                if(image==mask) step.unions.push_back(mask);
            }
            steps[p[0]][mixed].push_back(step);
        } while(std::next_permutation(p.begin(), p.begin()+n));
        for(int x=0;x<n;x++){table[0][x]=x; used[x]=1<<x;}
    }
    void visit(int rank, int defects, const std::vector<State>& states) {
        if(rank==n) {
            ++leaves;
            int count=0;
            for(auto s:states) count+=s.count;
            if(count>maximum){maximum=count; ties=0; best=table;}
            if(count==maximum) ++ties;
            return;
        }
        const Row& prev=table[rank-1];
        int anchor=std::find(prev.begin(),prev.begin()+n,rank)-prev.begin();
        for(int mixed=0;mixed<=1 && defects+mixed<=limit;mixed++)
        for(const auto& step:steps[anchor][mixed]){
            Row& row=table[rank];
            bool ok=true;
            for(int x=0;x<n;x++){
                row[x]=prev[step.next[x]];
                if(used[x] & (1<<row[x])){ok=false;break;}
            }
            if(!ok) continue;
            std::vector<State> children;
            for(int t:step.unions){
                int ways=0;
                for(auto s:states) if((s.mask & t)==t) ways+=s.count;
                children.push_back({t,ways});
            }
            for(int x=0;x<n;x++) used[x] |= 1<<row[x];
            visit(rank+1,defects+step.mixed,children);
            for(int x=0;x<n;x++) used[x] ^= 1<<row[x];
        }
    }
};
int main(int argc, char** argv){
    if(argc!=3) return 2;
    int n=std::atoi(argv[1]), limit=std::atoi(argv[2]);
    if(n<2||n>8||limit<0||limit>=n) return 2;
    Search s(n,limit);
    s.visit(1,0,{{s.full,1}});
    std::cout<<"n="<<n<<" defects<="<<limit<<" tables="<<s.leaves
             <<" max="<<s.maximum<<" ties="<<s.ties<<"\n";
    for(int i=0;i<n;i++){
        for(int x=0;x<n;x++) std::cout<<s.best[i][x];
        std::cout<<"\n";
    }
}
