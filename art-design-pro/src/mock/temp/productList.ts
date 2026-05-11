import avatar1 from '@/assets/images/avatar/avatar1.webp'
import avatar2 from '@/assets/images/avatar/avatar2.webp'
import avatar3 from '@/assets/images/avatar/avatar3.webp'
import avatar4 from '@/assets/images/avatar/avatar4.webp'
import avatar5 from '@/assets/images/avatar/avatar5.webp'
import avatar6 from '@/assets/images/avatar/avatar6.webp'
import avatar7 from '@/assets/images/avatar/avatar7.webp'
import avatar8 from '@/assets/images/avatar/avatar8.webp'
import avatar9 from '@/assets/images/avatar/avatar9.webp'
import avatar10 from '@/assets/images/avatar/avatar10.webp'

export interface Product {
  id: number
  name: string
  code: string
  category: 'electronics' | 'clothing' | 'food' | 'books'
  price: number
  stock: number
  status: '1' | '2'
  description: string
  created_at: string
  avatar: string
}

// 商品列表数据
export const PRODUCT_LIST_DATA: Product[] = [
  {
    id: 1,
    name: 'iPhone 15 Pro',
    code: 'P000001',
    category: 'electronics',
    price: 8999,
    stock: 50,
    status: '1',
    description: '苹果最新旗舰手机，A17 Pro芯片，Pro级相机系统',
    created_at: '2025-01-15 10:30:00',
    avatar: avatar1
  },
  {
    id: 2,
    name: 'MacBook Pro 16',
    code: 'P000002',
    category: 'electronics',
    price: 15999,
    stock: 30,
    status: '1',
    description: '专业级笔记本电脑，M3 Max芯片，32GB内存',
    created_at: '2025-01-16 09:20:00',
    avatar: avatar2
  },
  {
    id: 3,
    name: '耐克运动鞋',
    code: 'P000003',
    category: 'clothing',
    price: 899,
    stock: 200,
    status: '1',
    description: '专业运动跑鞋，透气舒适，适合各种运动场景',
    created_at: '2025-01-17 14:45:00',
    avatar: avatar3
  },
  {
    id: 4,
    name: '纯棉T恤',
    code: 'P000004',
    category: 'clothing',
    price: 199,
    stock: 500,
    status: '1',
    description: '100%纯棉面料，柔软舒适，多种颜色可选',
    created_at: '2025-01-18 11:20:00',
    avatar: avatar4
  },
  {
    id: 5,
    name: '进口巧克力礼盒',
    code: 'P000005',
    category: 'food',
    price: 299,
    stock: 150,
    status: '1',
    description: '瑞士进口巧克力，丝滑口感，完美礼品选择',
    created_at: '2025-01-19 16:30:00',
    avatar: avatar5
  },
  {
    id: 6,
    name: 'JavaScript高级程序设计',
    code: 'P000006',
    category: 'books',
    price: 129,
    stock: 80,
    status: '1',
    description: '前端开发经典书籍，全面深入讲解JS核心概念',
    created_at: '2025-01-20 08:15:00',
    avatar: avatar6
  },
  {
    id: 7,
    name: '索尼降噪耳机',
    code: 'P000007',
    category: 'electronics',
    price: 2499,
    stock: 45,
    status: '1',
    description: '无线降噪耳机，30小时续航，沉浸式音效',
    created_at: '2025-01-21 13:00:00',
    avatar: avatar7
  },
  {
    id: 8,
    name: '男士商务夹克',
    code: 'P000008',
    category: 'clothing',
    price: 599,
    stock: 120,
    status: '2',
    description: '商务休闲夹克，挺括有型，适合多种场合',
    created_at: '2025-01-22 10:45:00',
    avatar: avatar8
  },
  {
    id: 9,
    name: '有机绿茶',
    code: 'P000009',
    category: 'food',
    price: 159,
    stock: 100,
    status: '1',
    description: '高山有机绿茶，清香回甘，健康之选',
    created_at: '2025-01-23 09:30:00',
    avatar: avatar9
  },
  {
    id: 10,
    name: 'Vue3权威指南',
    code: 'PD010',
    category: 'books',
    price: 109,
    stock: 60,
    status: '1',
    description: 'Vue3框架完整教程，从入门到精通',
    created_at: '2025-01-24 15:20:00',
    avatar: avatar10
  },
  {
    id: 11,
    name: 'iPad Air',
    code: 'PD011',
    category: 'electronics',
    price: 4799,
    stock: 40,
    status: '1',
    description: '轻薄平板电脑，M2芯片，10.9英寸Liquid Retina屏幕',
    created_at: '2025-01-25 11:00:00',
    avatar: avatar1
  },
  {
    id: 12,
    name: '冬季羽绒服',
    code: 'PD012',
    category: 'clothing',
    price: 899,
    stock: 80,
    status: '2',
    description: '加厚羽绒服，保暖性能优异，时尚设计',
    created_at: '2025-01-26 14:10:00',
    avatar: avatar2
  },
  {
    id: 13,
    name: '坚果礼盒',
    code: 'PD013',
    category: 'food',
    price: 189,
    stock: 200,
    status: '1',
    description: '混合坚果礼盒，多种坚果组合，健康零食',
    created_at: '2025-01-27 10:25:00',
    avatar: avatar3
  },
  {
    id: 14,
    name: 'Python编程从入门到实践',
    code: 'PD014',
    category: 'books',
    price: 119,
    stock: 70,
    status: '1',
    description: '实战驱动的Python学习书籍，适合初学者',
    created_at: '2025-01-28 16:40:00',
    avatar: avatar4
  },
  {
    id: 15,
    name: '无线鼠标',
    code: 'PD015',
    category: 'electronics',
    price: 129,
    stock: 300,
    status: '1',
    description: '人体工学设计，静音按键，多设备连接',
    created_at: '2025-01-29 09:55:00',
    avatar: avatar5
  },
  {
    id: 16,
    name: '牛仔裤',
    code: 'PD016',
    category: 'clothing',
    price: 299,
    stock: 150,
    status: '1',
    description: '经典款牛仔裤，百搭耐看，舒适透气',
    created_at: '2025-01-30 13:20:00',
    avatar: avatar6
  },
  {
    id: 17,
    name: '咖啡豆礼盒',
    code: 'PD017',
    category: 'food',
    price: 169,
    stock: 90,
    status: '1',
    description: '精选咖啡豆，中度烘焙，香气浓郁',
    created_at: '2025-01-31 11:30:00',
    avatar: avatar7
  },
  {
    id: 18,
    name: '设计模式解析',
    code: 'PD018',
    category: 'books',
    price: 89,
    stock: 50,
    status: '2',
    description: '深入讲解23种设计模式，提升代码质量',
    created_at: '2025-02-01 15:45:00',
    avatar: avatar8
  },
  {
    id: 19,
    name: '机械键盘',
    code: 'PD019',
    category: 'electronics',
    price: 699,
    stock: 60,
    status: '1',
    description: '机械轴键盘，RGB背光，打字手感优秀',
    created_at: '2025-02-02 10:15:00',
    avatar: avatar9
  },
  {
    id: 20,
    name: '羊毛围巾',
    code: 'PD020',
    category: 'clothing',
    price: 399,
    stock: 70,
    status: '1',
    description: '100%羊毛围巾，柔软保暖，时尚百搭',
    created_at: '2025-02-03 14:00:00',
    avatar: avatar10
  }
]

// 分页工具函数
export const paginateData = (
  data: Product[],
  current: number,
  size: number
): { records: Product[]; total: number; current: number; size: number } => {
  const total = data.length
  const startIndex = (current - 1) * size
  const endIndex = startIndex + size
  const paginatedData = data.slice(startIndex, endIndex)

  return {
    records: paginatedData,
    total,
    current,
    size
  }
}
