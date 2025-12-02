// index.js
const app = getApp()

Page({
  data: {
    motto: '晋龙鸡蛋价格走势',
    userInfo: {},
    hasUserInfo: false,
    canIUse: wx.canIUse('button.open-type.getUserInfo'),
    canIUseGetUserProfile: false,
    canIUseOpenData: wx.canIUse('open-data.type.userAvatarUrl') && wx.canIUse('open-data.type.userNickName'),
    prices: [],
    chartData: [],
    latestPrice: null
  },

  onLoad() {
    // 检查是否支持 getUserProfile
    if (wx.getUserProfile) {
      this.setData({
        canIUseGetUserProfile: true
      })
    }
    
    // 加载价格数据
    this.loadPriceData()
  },

  loadPriceData(callback) {
    // 修改为直接获取 prices_data.json 文件
    wx.request({
      url: `${app.globalData.apiUrl}/prices_data.json`,
      success: (res) => {
        if (res.data.success) {
          this.setData({
            prices: res.data.data
          })
          
          // 处理图表数据
          this.processChartData(res.data.data)
        } else {
          wx.showToast({
            title: '数据加载失败',
            icon: 'error'
          })
        }
      },
      fail: () => {
        wx.showToast({
          title: '网络请求失败',
          icon: 'error'
        })
      },
      complete: () => {
        if (callback && typeof callback === 'function') {
          callback();
        }
      }
    })
    
    // 加载最新价格数据
    wx.request({
      url: `${app.globalData.apiUrl}/latest_data.json`,
      success: (res) => {
        if (res.data.success) {
          this.setData({
            latestPrice: res.data.data
          })
        }
      },
      complete: () => {
        if (callback && typeof callback === 'function') {
          callback();
        }
      }
    })
  },

  processChartData(prices) {
    // 准备图表数据
    const chartData = prices.map(item => ({
      date: item.date,
      value: item.price
    }))
    
    this.setData({
      chartData: chartData
    })
  },

  getUserProfile(e) {
    // 推荐使用getUserProfile获取用户信息
    wx.getUserProfile({
      desc: '展示用户信息',
      success: (res) => {
        this.setData({
          userInfo: res.userInfo,
          hasUserInfo: true
        })
      }
    })
  },

  getUserInfo(e) {
    // 已废弃，保留为了兼容
    this.setData({
      userInfo: e.detail.userInfo,
      hasUserInfo: true
    })
  },

  onShow() {
    // 页面显示时重新加载数据
    this.loadPriceData();
  },

  refreshData() {
    wx.showLoading({
      title: '正在刷新数据...',
    })
    
    // 重新加载数据
    this.loadPriceData(() => {
      // 数据加载完成后的回调
      wx.hideLoading()
      wx.showToast({
        title: '刷新成功',
        icon: 'success'
      })
    })
  }
})