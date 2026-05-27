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


import com.dao.DiscussyonghuyoujiDao;
import com.entity.DiscussyonghuyoujiEntity;
import com.service.DiscussyonghuyoujiService;
import com.entity.vo.DiscussyonghuyoujiVO;
import com.entity.view.DiscussyonghuyoujiView;

@Service("discussyonghuyoujiService")
public class DiscussyonghuyoujiServiceImpl extends ServiceImpl<DiscussyonghuyoujiDao, DiscussyonghuyoujiEntity> implements DiscussyonghuyoujiService {
	
	
    @Override
    public PageUtils queryPage(Map<String, Object> params) {
        Page<DiscussyonghuyoujiEntity> page = this.selectPage(
                new Query<DiscussyonghuyoujiEntity>(params).getPage(),
                new EntityWrapper<DiscussyonghuyoujiEntity>()
        );
        return new PageUtils(page);
    }
    
    @Override
	public PageUtils queryPage(Map<String, Object> params, Wrapper<DiscussyonghuyoujiEntity> wrapper) {
		  Page<DiscussyonghuyoujiView> page =new Query<DiscussyonghuyoujiView>(params).getPage();
	        page.setRecords(baseMapper.selectListView(page,wrapper));
	    	PageUtils pageUtil = new PageUtils(page);
	    	return pageUtil;
 	}
    
    @Override
	public List<DiscussyonghuyoujiVO> selectListVO(Wrapper<DiscussyonghuyoujiEntity> wrapper) {
 		return baseMapper.selectListVO(wrapper);
	}
	
	@Override
	public DiscussyonghuyoujiVO selectVO(Wrapper<DiscussyonghuyoujiEntity> wrapper) {
 		return baseMapper.selectVO(wrapper);
	}
	
	@Override
	public List<DiscussyonghuyoujiView> selectListView(Wrapper<DiscussyonghuyoujiEntity> wrapper) {
		return baseMapper.selectListView(wrapper);
	}

	@Override
	public DiscussyonghuyoujiView selectView(Wrapper<DiscussyonghuyoujiEntity> wrapper) {
		return baseMapper.selectView(wrapper);
	}


}
