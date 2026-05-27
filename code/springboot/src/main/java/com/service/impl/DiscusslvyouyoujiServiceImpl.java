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


import com.dao.DiscusslvyouyoujiDao;
import com.entity.DiscusslvyouyoujiEntity;
import com.service.DiscusslvyouyoujiService;
import com.entity.vo.DiscusslvyouyoujiVO;
import com.entity.view.DiscusslvyouyoujiView;

@Service("discusslvyouyoujiService")
public class DiscusslvyouyoujiServiceImpl extends ServiceImpl<DiscusslvyouyoujiDao, DiscusslvyouyoujiEntity> implements DiscusslvyouyoujiService {
	
	
    @Override
    public PageUtils queryPage(Map<String, Object> params) {
        Page<DiscusslvyouyoujiEntity> page = this.selectPage(
                new Query<DiscusslvyouyoujiEntity>(params).getPage(),
                new EntityWrapper<DiscusslvyouyoujiEntity>()
        );
        return new PageUtils(page);
    }
    
    @Override
	public PageUtils queryPage(Map<String, Object> params, Wrapper<DiscusslvyouyoujiEntity> wrapper) {
		  Page<DiscusslvyouyoujiView> page =new Query<DiscusslvyouyoujiView>(params).getPage();
	        page.setRecords(baseMapper.selectListView(page,wrapper));
	    	PageUtils pageUtil = new PageUtils(page);
	    	return pageUtil;
 	}
    
    @Override
	public List<DiscusslvyouyoujiVO> selectListVO(Wrapper<DiscusslvyouyoujiEntity> wrapper) {
 		return baseMapper.selectListVO(wrapper);
	}
	
	@Override
	public DiscusslvyouyoujiVO selectVO(Wrapper<DiscusslvyouyoujiEntity> wrapper) {
 		return baseMapper.selectVO(wrapper);
	}
	
	@Override
	public List<DiscusslvyouyoujiView> selectListView(Wrapper<DiscusslvyouyoujiEntity> wrapper) {
		return baseMapper.selectListView(wrapper);
	}

	@Override
	public DiscusslvyouyoujiView selectView(Wrapper<DiscusslvyouyoujiEntity> wrapper) {
		return baseMapper.selectView(wrapper);
	}


}
