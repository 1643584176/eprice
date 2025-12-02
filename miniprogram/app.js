// app.js
App({
  onLaunch() {
    // 展示本地存储能力
    const logs = wx.getStorageSync('logs') || []
    logs.unshift(Date.now())
    wx.setStorageSync('logs', logs)

    // 登录
    wx.login({
      success: res => {
        // 发送 res.code 到后台换取 openId, sessionKey, unionId
      }
    })
  },
  globalData: {
    userInfo: null,
    // 修改为 GitHub Pages 的地址，部署时需要替换为实际的用户名和仓库名
    apiUrl: 'https://<your-github-username>.github.io/<repository-name>/data'
  }
})