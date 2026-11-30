// Independent full seven-layer dynamic program. Components are formed by
// union-find. There is no middle cut and no pairing of left/right frontiers.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <vector>

using Label = std::array<int,8>;
using Counts = std::vector<int>;
using Antichain = std::vector<Counts>;

int pack(const Label& p) {
    int code=0;
    for(int i=0;i<8;i++) code |= p[i]<<(3*i);
    return code;
}
Label unpack(int code){
    Label p{};
    for(int i=0;i<8;i++) p[i]=(code>>(3*i))&7;
    return p;
}
int root(Label& parent,int x){
    while(parent[x]!=x) x=parent[x];
    return x;
}
void merge(Label& parent,int a,int b){
    a=root(parent,a); b=root(parent,b);
    parent[std::max(a,b)]=std::min(a,b);
}
// Append the blocks of the new partition to the components of the old window.
int joined(int old,const Label& rename,const Label& current,int minsize){
    Label parent=current;
    Label blocks=unpack(old);
    for(int i=0;i<8;i++) merge(parent,rename[i],rename[blocks[i]]);
    Label sizes{};
    for(int i=0;i<8;i++){parent[i]=root(parent,i); sizes[parent[i]]++;}
    for(int s:sizes) if(s && s<minsize) return -1;
    return pack(parent);
}

struct Partition {
    Label owner{},image{};
    std::vector<int> shape, unions;
    int representative;
};
std::vector<Partition> all;
std::map<std::vector<int>,int> reps;
void generate(Label p,int i,int classes){
    if(i<8){
        for(int j=0;j<=classes;j++){
            p[i]=j; generate(p,i+1,classes+(j==classes));
        }
        return;
    }
    std::vector<std::vector<int>> blocks(classes);
    for(int j=0;j<8;j++) blocks[p[j]].push_back(j);
    for(auto& b:blocks) if(b.size()<2) return;
    std::sort(blocks.begin(),blocks.end(),[](const auto& a,const auto& b){
        if(a.size()!=b.size()) return a.size()<b.size();
        return a<b;
    });
    Partition part;
    int offset=0;
    for(auto& b:blocks){
        part.shape.push_back(b.size());
        for(int j:b){part.owner[j]=b[0]; part.image[offset++]=j;}
    }
    for(int m=0;m<256;m++){
        bool invariant=true;
        for(int j=0;j<8;j++)
            if(((m>>j)^(m>>part.owner[j]))&1) invariant=false;
        if(invariant) part.unions.push_back(m);
    }
    all.push_back(part);
}
bool dominates(const Counts& a,const Counts& b){
    for(size_t i=0;i<a.size();i++) if(a[i]<b[i]) return false;
    return true;
}
void put(Antichain& out,Counts v){
    for(const auto& x:out) if(dominates(x,v)) return;
    out.erase(std::remove_if(out.begin(),out.end(),[&](const Counts& x){return dominates(v,x);}),out.end());
    out.push_back(std::move(v));
}

using Key = std::array<int,3>; // two-layer components, three-layer components, capped defect count
using States = std::map<Key,Antichain>;
int main(){
    generate(Label{},0,0);
    assert(all.size()==715);
    for(size_t i=0;i<all.size();i++){
        bool canonical=true;
        for(int j=0;j<8;j++) canonical &= (all[i].image[j]==j);
        if(canonical) reps[all[i].shape]=i;
    }
    assert(reps.size()==7);
    for(auto& p:all) p.representative=reps.at(p.shape);
    std::map<int,States> prev;
    for(const auto& item:reps){
        int i=item.second;
        prev[i][{-1,-1,int(item.first.size()!=4)}]={Counts(all[i].unions.size(),1)};
    }
    for(int depth=2;depth<=7;depth++){
        std::map<int,States> next;
        for(auto& item:reps){
            int qi=item.second;
            const auto& q=all[qi];
            for(auto& p:all){
                const auto& canonical=all[p.representative];
                int join2=joined(pack(canonical.owner),p.image,q.owner,3);
                if(join2<0) continue;
                std::vector<std::vector<int>> sources(q.unions.size());
                for(size_t j=0;j<canonical.unions.size();j++){
                    int mask=0;
                    for(int k=0;k<8;k++) if(canonical.unions[j]&(1<<k)) mask |= 1<<p.image[k];
                    for(size_t h=0;h<q.unions.size();h++)
                        if((mask&q.unions[h])==q.unions[h]) sources[h].push_back(j);
                }
                for(auto& entry:prev.at(p.representative)){
                    const auto& key=entry.first;
                    int join3=-1;
                    if(depth>=3){
                        join3=joined(key[0],p.image,q.owner,4);
                        if(join3<0) continue;
                    }
                    if(depth>=4 && joined(key[1],p.image,q.owner,5)<0) continue;
                    int d=std::min(2,key[2]+int(q.shape.size()!=4));
                    auto& dest=next[qi][{join2,join3,d}];
                    for(auto& v:entry.second){
                        Counts w(q.unions.size());
                        for(size_t h=0;h<w.size();h++) for(int j:sources[h]) w[h]+=v[j];
                        put(dest,std::move(w));
                    }
                }
            }
        }
        prev=std::move(next);
    }
    std::array<int,3> bound{};
    for(auto& type:prev) for(auto& state:type.second) for(auto& v:state.second){
        int& best=bound[state.first[2]];
        best=std::max(best,std::accumulate(v.begin(),v.end(),0));
    }
    std::cout<<"full-length relaxed maxima (0,1,at least 2 mixed) "
             <<bound[0]<<" "<<bound[1]<<" "<<bound[2]<<"\n";
}
