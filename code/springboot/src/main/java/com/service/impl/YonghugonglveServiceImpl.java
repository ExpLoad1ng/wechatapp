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


import com.dao.YonghugonglveDao;
import com.entity.YonghugonglveEntity;
import com.service.YonghugonglveService;
import com.entity.vo.YonghugonglveVO;
import com.entity.view.YonghugonglveView;

@Service("yonghugonglveService")
public class YonghugonglveServiceImpl extends ServiceImpl<YonghugonglveDao, YonghugonglveEntity> implements YonghugonglveService {
	
	
    @Override
    public PageUtils queryPage(Map<String, Object> params) {
        Page<YonghugonglveEntity> page = this.selectPage(
                new Query<YonghugonglveEntity>(params).getPage(),
                new EntityWrapper<YonghugonglveEntity>()
        );
        return new PageUtils(page);
    }
    
    @Override
	public PageUtils queryPage(Map<String, Object> params, Wrapper<YonghugonglveEntity> wrapper) {
		  Page<YonghugonglveView> page =new Query<YonghugonglveView>(params).getPage();
	        page.setRecords(baseMapper.selectListView(page,wrapper));
	    	PageUtils pageUtil = new PageUtils(page);
	    	return pageUtil;
 	}
    
    @Override
	public List<YonghugonglveVO> selectListVO(Wrapper<YonghugonglveEntity> wrapper) {
 		return baseMapper.selectListVO(wrapper);
	}
	
	@Override
	public YonghugonglveVO selectVO(Wrapper<YonghugonglveEntity> wrapper) {
 		return baseMapper.selectVO(wrapper);
	}
	
	@Override
	public List<YonghugonglveView> selectListView(Wrapper<YonghugonglveEntity> wrapper) {
		return baseMapper.selectListView(wrapper);
	}

	@Override
	public YonghugonglveView selectView(Wrapper<YonghugonglveEntity> wrapper) {
		return baseMapper.selectView(wrapper);
	}


}
