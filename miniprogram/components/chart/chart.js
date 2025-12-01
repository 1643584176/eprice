// components/chart/chart.js
Component({
  properties: {
    // 图表数据
    chartData: {
      type: Array,
      value: []
    }
  },

  data: {
    canvasWidth: 0,
    canvasHeight: 0
  },

  lifetimes: {
    attached() {
      // 组件实例进入页面节点树时执行
      const that = this
      wx.createSelectorQuery()
        .in(this)
        .select('#priceChart')
        .boundingClientRect(function(rect) {
          if (rect) {
            that.setData({
              canvasWidth: rect.width,
              canvasHeight: rect.height
            })
          }
        })
        .exec()
    }
  },

  observers: {
    'chartData': function(newVal) {
      if (newVal.length > 0) {
        this.drawChart()
      }
    }
  },

  methods: {
    drawChart() {
      const chartData = this.data.chartData
      if (!chartData || chartData.length === 0) return

      const query = wx.createSelectorQuery().in(this)
      const canvas = query.select('#priceChart')
      canvas.fields({ node: true, size: true }).exec((res) => {
        const canvas = res[0].node
        const ctx = canvas.getContext('2d')

        const dpr = wx.getSystemInfoSync().pixelRatio
        canvas.width = res[0].width * dpr
        canvas.height = res[0].height * dpr
        ctx.scale(dpr, dpr)

        const width = res[0].width
        const height = res[0].height

        // 清空画布
        ctx.clearRect(0, 0, width, height)

        // 设置样式
        ctx.strokeStyle = '#FF9900'
        ctx.lineWidth = 2

        // 找到最大值和最小值
        let maxPrice = Math.max(...chartData.map(item => item.value))
        let minPrice = Math.min(...chartData.map(item => item.value))
        
        // 添加一些边距
        const padding = 20
        const chartWidth = width - 2 * padding
        const chartHeight = height - 2 * padding
        
        // 计算每个点的坐标
        const points = []
        const stepX = chartWidth / (chartData.length - 1)
        
        for (let i = 0; i < chartData.length; i++) {
          const x = padding + i * stepX
          // 根据价格计算y坐标（注意canvas坐标系y轴向下）
          const y = padding + chartHeight - ((chartData[i].value - minPrice) / (maxPrice - minPrice)) * chartHeight
          points.push({ x, y })
        }
        
        // 绘制折线
        ctx.beginPath()
        ctx.moveTo(points[0].x, points[0].y)
        for (let i = 1; i < points.length; i++) {
          ctx.lineTo(points[i].x, points[i].y)
        }
        ctx.stroke()
        
        // 绘制数据点
        ctx.fillStyle = '#FF9900'
        for (let i = 0; i < points.length; i++) {
          ctx.beginPath()
          ctx.arc(points[i].x, points[i].y, 3, 0, 2 * Math.PI)
          ctx.fill()
        }
        
        // 绘制坐标轴
        ctx.strokeStyle = '#ccc'
        ctx.lineWidth = 1
        ctx.beginPath()
        // X轴
        ctx.moveTo(padding, height - padding)
        ctx.lineTo(width - padding, height - padding)
        // Y轴
        ctx.moveTo(padding, padding)
        ctx.lineTo(padding, height - padding)
        ctx.stroke()
        
        // 绘制价格标签
        ctx.fillStyle = '#666'
        ctx.font = '12px sans-serif'
        ctx.textAlign = 'right'
        ctx.fillText(maxPrice.toFixed(2), padding - 5, padding + 10)
        ctx.fillText(minPrice.toFixed(2), padding - 5, height - padding)
        
        // 绘制中间价格点
        const midPrice = (maxPrice + minPrice) / 2
        const midY = padding + chartHeight / 2
        ctx.fillText(midPrice.toFixed(2), padding - 5, midY)
      })
    }
  }
})