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


import com.dao.DiscussyonghugonglveDao;
import com.entity.DiscussyonghugonglveEntity;
import com.service.DiscussyonghugonglveService;
import com.entity.vo.DiscussyonghugonglveVO;
import com.entity.view.DiscussyonghugonglveView;

@Service("discussyonghugonglveService")
public class DiscussyonghugonglveServiceImpl extends ServiceImpl<DiscussyonghugonglveDao, DiscussyonghugonglveEntity> implements DiscussyonghugonglveService {
	
	
    @Override
    public PageUtils queryPage(Map<String, Object> params) {
        Page<DiscussyonghugonglveEntity> page = this.selectPage(
                new Query<DiscussyonghugonglveEntity>(params).getPage(),
                new EntityWrapper<DiscussyonghugonglveEntity>()
        );
        return new PageUtils(page);
    }
    
    @Override
	public PageUtils queryPage(Map<String, Object> params, Wrapper<DiscussyonghugonglveEntity> wrapper) {
		  Page<DiscussyonghugonglveView> page =new Query<DiscussyonghugonglveView>(params).getPage();
	        page.setRecords(baseMapper.selectListView(page,wrapper));
	    	PageUtils pageUtil = new PageUtils(page);
	    	return pageUtil;
 	}
    
    @Override
	public List<DiscussyonghugonglveVO> selectListVO(Wrapper<DiscussyonghugonglveEntity> wrapper) {
 		return baseMapper.selectListVO(wrapper);
	}
	
	@Override
	public DiscussyonghugonglveVO selectVO(Wrapper<DiscussyonghugonglveEntity> wrapper) {
 		return baseMapper.selectVO(wrapper);
	}
	
	@Override
	public List<DiscussyonghugonglveView> selectListView(Wrapper<DiscussyonghugonglveEntity> wrapper) {
		return baseMapper.selectListView(wrapper);
	}

	@Override
	public DiscussyonghugonglveView selectView(Wrapper<DiscussyonghugonglveEntity> wrapper) {
		return baseMapper.selectView(wrapper);
	}


}
