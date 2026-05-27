const base = {
    get() {
        return {
            url : "http://localhost:8080/springbootfkle8/",
            name: "springbootfkle8",
            // 退出到首页链接
            indexUrl: 'http://localhost:8080/springbootfkle8/front/h5/index.html'
        };
    },
    getProjectName(){
        return {
            projectName: "河南省南阳市文旅管理平台"
        } 
    }
}
export default base
