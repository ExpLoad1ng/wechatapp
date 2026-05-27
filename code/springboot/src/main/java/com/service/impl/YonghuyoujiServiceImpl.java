package com.service.impl;

import org.springframework.stereotype.Service;
import java.util.Map;
import java.util.List;

import com.baomidou.mybatisplus.mapper.Wrapper;
import com.baomidou.mybatisplus.mapper.EntityWrapper;
import com.baomidou.mybatisplus.plugins.Page;
import com.baomidou.mybatisplus.service.impl.ServiceImpl;
import com.utils.PageUtils;
import com.utils.Query;


import com.dao.YonghuyoujiDao;
import com.entity.YonghuyoujiEntity;
import com.service.YonghuyoujiService;
import com.entity.vo.YonghuyoujiVO;
import com.entity.view.YonghuyoujiView;

@Service("yonghuyoujiService")
public class YonghuyoujiServiceImpl extends ServiceImpl<YonghuyoujiDao, YonghuyoujiEntity> implements YonghuyoujiService {
	
	
    @Override
    public PageUtils queryPage(Map<String, Object> params) {
        Page<YonghuyoujiEntity> page = this.selectPage(
                new Query<YonghuyoujiEntity>(params).getPage(),
                new EntityWrapper<YonghuyoujiEntity>()
        );
        return new PageUtils(page);
    }
    
    @Override
	public PageUtils queryPage(Map<String, Object> params, Wrapper<YonghuyoujiEntity> wrapper) {
		  Page<YonghuyoujiView> page =new Query<YonghuyoujiView>(params).getPage();
	        page.setRecords(baseMapper.selectListView(page,wrapper));
	    	PageUtils pageUtil = new PageUtils(page);
	    	return pageUtil;
 	}
    
    @Override
	public List<YonghuyoujiVO> selectListVO(Wrapper<YonghuyoujiEntity> wrapper) {
 		return baseMapper.selectListVO(wrapper);
	}
	
	@Override
	public YonghuyoujiVO selectVO(Wrapper<YonghuyoujiEntity> wrapper) {
 		return baseMapper.selectVO(wrapper);
	}
	
	@Override
	public List<YonghuyoujiView> selectListView(Wrapper<YonghuyoujiEntity> wrapper) {
		return baseMapper.selectListView(wrapper);
	}

	@Override
	public YonghuyoujiView selectView(Wrapper<YonghuyoujiEntity> wrapper) {
		return baseMapper.selectView(wrapper);
	}


}
